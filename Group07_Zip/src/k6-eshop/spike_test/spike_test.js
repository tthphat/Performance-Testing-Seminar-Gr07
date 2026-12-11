// ============================================================================
// Kịch bản 3: Spike & Stress Test (spike_test.js) - EShop Performance Testing
// Student: Truong Thanh Phat (23120319) - Nhóm 07
// ============================================================================
// Mục tiêu kỹ thuật (Flash Sale Sốc Tải Thực):
// - Tăng vọt đột ngột gấp 20 lần tải nền: từ 50 lên 1,000 VUs chỉ trong 15 giây
// - Đổi Workload Mix sang hành vi săn Flash Sale: 40% Search - 10% Detail - 50% Cart & Checkout
// - Rút ngắn Think Time (0.1s - 0.3s) để đẩy áp lực thật lên:
//   1. CPU đơn luồng Node.js Event Loop (chạm ngưỡng 80% - 100% 1 core)
//   2. Khóa ghi đơn luồng SQLite (SQLite Write Lock / P95-P99 vượt trần SLO 500ms)
//   3. Rò rỉ RAM tại biến toàn cục userCarts (RAM tăng vọt vượt mốc 300 MB)
// - Quan sát pha Recovery (hạ từ 1,000 -> 50 -> 0 VUs): Latency & CPU phục hồi
//   nhưng RAM không hạ về mức ban đầu do userCarts không được giải phóng.
//
// Mô hình tải (Stages - Tổng thời gian: 3 phút 15 giây):
// 1. Stage 1 (30s):   Warm-up lên 50 VUs (Tải nền bình thường)
// 2. Stage 2 (15s):   Sốc tải dốc đứng 50 -> 1,000 VUs (Flash Sale 00:00)
// 3. Stage 3 (1m30s): Duy trì đỉnh sốc tải 1,000 VUs (Peak Stress)
// 4. Stage 4 (45s):   Hạ tải về 50 VUs (Quan sát phục hồi dưới tải nền)
// 5. Stage 5 (15s):   Hạ tải về 0 VU (Kết thúc an toàn)
// ============================================================================

import http from 'k6/http';
import { check, sleep } from 'k6';
import { SharedArray } from 'k6/data';
import { Counter, Rate, Trend } from 'k6/metrics';
import { htmlReport } from '../bundle.js';
import { textSummary } from 'https://jslib.k6.io/k6-summary/0.0.1/index.js';

// ---------------------------------------------------------------- CONFIG ---
const BASE_URL = __ENV.BASE_URL || 'http://localhost:3000';
const COUPON_CODE = __ENV.COUPON_CODE || 'SAVE10';
const PEAK_VUS = parseInt(__ENV.PEAK_VUS || '1000', 10);

// Flash Sale Workload Mix: 40% Search, 10% Detail, 50% Cart & Checkout
const WORKLOAD_MIX = {
  browse: 0.40,
  detail: 0.10,
  // Còn lại 50% là Cart & Checkout để ép SQLite Write Lock + RAM userCarts
};

const KEYWORDS = ['iphone', 'samsung', 'macbook', 'airpods', 'keychron', 'pro'];
const FALLBACK_PRODUCTS = [
  { id: 1, name: 'iPhone 15 Pro Max', price: 30000000 },
  { id: 2, name: 'Samsung Galaxy S24 Ultra', price: 28000000 },
  { id: 3, name: 'MacBook Pro M3', price: 45000000 },
];

// Metadata đơn hàng (~3 KB/item) mô phỏng dữ liệu giỏ hàng thực tế (cấu hình biến thể,
// khuyến mãi, ghi chú giao hàng) -> khuếch đại rõ rò rỉ RAM tại userCarts trong server.js
const FLASH_SALE_METADATA = 'FLASH_SALE_2026_VARIANT_PRO_MAX_256GB_TITANIUM_'.repeat(65);

// Nạp danh sách 501 tài khoản từ users.csv
const users = new SharedArray('eshop_users', function () {
  const content = open('../users.csv');
  const lines = content.split('\n').slice(1).filter((l) => l.trim().length > 0);
  return lines.map((line) => {
    const [email, password, id] = line.trim().split(',');
    return { email, password, id: parseInt(id, 10) };
  });
});

// Custom Metrics để bắt lỗi nghẽn SQLite & đo độ trễ checkout dưới áp lực cực đại
const sqliteLockErrors = new Counter('sqlite_lock_errors_total');
const checkoutFailureRate = new Rate('checkout_failure_rate');
const spikeCheckoutLatency = new Trend('spike_checkout_latency_ms');
const successfulCheckouts = new Counter('successful_checkouts_total');

// --------------------------------------------------------------- OPTIONS ---
export const options = {
  scenarios: {
    spike_test: {
      executor: 'ramping-vus',
      startVUs: 0,
      stages: [
        { duration: '30s', target: 50 },         // Pha 1: Tải nền bình thường 50 VUs
        { duration: '15s', target: PEAK_VUS },   // Pha 2: Sốc tải dốc đứng 50 -> 1,000 VUs (15s)
        { duration: '1m30s', target: PEAK_VUS }, // Pha 3: Duy trì đỉnh sốc tải 1,000 VUs (90s)
        { duration: '45s', target: 50 },         // Pha 4: Hạ về tải nền 50 VUs đo độ phục hồi
        { duration: '15s', target: 0 },          // Pha 5: Hạ tải về 0
      ],
      gracefulStop: '30s',
    },
  },
  thresholds: {
    // Ngưỡng quan sát cho Spike Test (giữ nguyên SLO để thấy rõ thời điểm vi phạm dưới sốc tải)
    http_req_duration: ['p(95)<500'],
    http_req_failed: ['rate<0.10'],
    checks: ['rate>0.90'],
    'http_req_duration{endpoint:checkout}': ['p(95)<3000'],
  },
  summaryTrendStats: ['avg', 'min', 'med', 'p(90)', 'p(95)', 'p(99)', 'max'],
};

// ----------------------------------------------------------------- SETUP ---
export function setup() {
  console.log(`[Spike Setup] Đang kiểm tra kết nối tới EShop tại ${BASE_URL}...`);
  const res = http.get(`${BASE_URL}/api/products?search=`, { tags: { endpoint: 'setup' } });
  let products = FALLBACK_PRODUCTS;
  try {
    const list = res.json();
    if (Array.isArray(list) && list.length > 0) products = list;
  } catch (_) { }
  console.log(
    `[Spike Setup] Chuẩn bị sốc tải đỉnh ${PEAK_VUS} VUs (40% Search / 10% Detail / 50% Checkout) với ${products.length} sản phẩm và ${users.length} tài khoản.`
  );
  return { products };
}

// ------------------------------------------------------------- VU STATE ---
let token = null;
let currentUserId = null;
let isFirstRun = true;

function authHeaders() {
  return {
    'Content-Type': 'application/json',
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
  };
}

function loginVU(email, password) {
  const payload = JSON.stringify({ email, password });
  const res = http.post(`${BASE_URL}/api/login`, payload, {
    headers: { 'Content-Type': 'application/json' },
    tags: { endpoint: 'login' },
    timeout: '10s',
  });

  const ok = check(res, {
    '[Login] status 200': (r) => r.status === 200,
  });

  if (ok) {
    try {
      const body = res.json();
      if (body && body.token) {
        token = body.token;
        currentUserId = body.user ? body.user.id : 2;
      }
    } catch (_) { }
  }
}

const pick = (arr) => arr[Math.floor(Math.random() * arr.length)];

// ----------------------------------------------------- WORKLOAD ACTIONS ---
function actionSearch() {
  const q = Math.random() < 0.3 ? '' : pick(KEYWORDS);
  const res = http.get(`${BASE_URL}/api/products?search=${encodeURIComponent(q)}`, {
    headers: authHeaders(),
    tags: { endpoint: 'search' },
    timeout: '10s',
  });
  check(res, { '[Search] status 200': (r) => r.status === 200 });
}

function actionProductDetail(products) {
  const item = pick(products);
  const res = http.get(`${BASE_URL}/api/products/${item.id}`, {
    headers: authHeaders(),
    tags: { endpoint: 'product_detail' },
    timeout: '10s',
  });
  check(res, { '[Detail] status 200': (r) => r.status === 200 });
}

function actionCheckoutFlow(products) {
  const item = pick(products);
  const price = item.price || 500000;

  // 1. Add to cart (đẩy payload thực tế vào userCarts in-memory trong server.js)
  const cartRes = http.post(
    `${BASE_URL}/api/cart`,
    JSON.stringify({
      id: item.id,
      name: item.name,
      price: price,
      quantity: 1,
      flash_sale_note: FLASH_SALE_METADATA,
      timestamp: Date.now(),
    }),
    { headers: authHeaders(), tags: { endpoint: 'add_to_cart' }, timeout: '10s' }
  );
  check(cartRes, { '[Cart] status 200': (r) => r.status === 200 });

  // 2. Apply Coupon
  let finalAmount = price;
  if (COUPON_CODE && price >= 300000) {
    const couponRes = http.post(
      `${BASE_URL}/api/apply-coupon`,
      JSON.stringify({ code: COUPON_CODE, total_amount: price, user_id: currentUserId }),
      { headers: authHeaders(), tags: { endpoint: 'apply_coupon' }, timeout: '10s' }
    );
    if (couponRes.status === 200) {
      try {
        const cBody = couponRes.json();
        if (cBody && cBody.final_amount) finalAmount = cBody.final_amount;
      } catch (_) { }
    }
  }

  // 3. Checkout - ĐIỂM NÓNG GÂY NGHẼN KHÓA GHI SQLITE
  const startCheckout = Date.now();
  const checkoutRes = http.post(
    `${BASE_URL}/api/checkout`,
    JSON.stringify({
      total_amount: finalAmount,
      shipping_address: '123 Cao Thang, Quan 3, TP.HCM',
    }),
    { headers: authHeaders(), tags: { endpoint: 'checkout' }, timeout: '10s' }
  );

  const duration = Date.now() - startCheckout;
  spikeCheckoutLatency.add(duration);

  const isLocked =
    checkoutRes.status === 500 ||
    checkoutRes.status === 0 ||
    (checkoutRes.body && checkoutRes.body.includes('SQLITE_BUSY'));

  if (isLocked) {
    sqliteLockErrors.add(1);
    checkoutFailureRate.add(1);
  } else {
    const isOk = check(checkoutRes, {
      '[Checkout] status 200': (r) => r.status === 200,
    });
    checkoutFailureRate.add(isOk ? 0 : 1);
    if (isOk) successfulCheckouts.add(1);
  }

  // 4. My orders
  const ordersRes = http.get(`${BASE_URL}/api/orders/my-orders`, {
    headers: authHeaders(),
    tags: { endpoint: 'my_orders' },
    timeout: '10s',
  });
  check(ordersRes, { '[Orders] status 200': (r) => r.status === 200 });
}

// ------------------------------------------------------------- MAIN LOOP ---
export default function (data) {
  if (isFirstRun) {
    sleep(Math.random() * 1.5);
    isFirstRun = false;
  }

  if (!token) {
    const user = users[(__VU - 1) % users.length];
    loginVU(user.email, user.password);
  }

  const rand = Math.random();
  if (rand < WORKLOAD_MIX.browse) {
    actionSearch();
  } else if (rand < WORKLOAD_MIX.browse + WORKLOAD_MIX.detail) {
    actionProductDetail(data.products);
  } else {
    actionCheckoutFlow(data.products);
  }

  // Think time ngắn kiểu Flash Sale (100ms - 300ms) để đẩy RPS & áp lực CPU/RAM lên mức sốc
  sleep(Math.random() * 0.2 + 0.1);
}

// ----------------------------------------------------------- HTML REPORT ---
export function handleSummary(data) {
  return {
    'spike_report.html': htmlReport(data),
    stdout: textSummary(data, { indent: ' ', enableColors: true }),
  };
}
