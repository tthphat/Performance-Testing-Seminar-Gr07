// ============================================================================
// Kịch bản 4: Endurance / Soak Test (endurance_test.js) - EShop Performance Testing
// Student: Truong Thanh Phat (23120319) - Nhóm 07
// ============================================================================
// Mục tiêu kỹ thuật:
// - Kiểm tra độ bền (Reliability & Soak Testing) của hệ thống dưới mức tải nền
//   ổn định (50 VUs) kéo dài 30 phút (có thể tùy chỉnh qua -e ENDURANCE_DURATION=...)
// - Sử dụng Workload Mix thực tế đầy đủ 70% Search - 25% Detail - 5% Cart & Checkout
//   (thay vì chỉ đọc 90/10) để bao phủ cả API có trạng thái (stateful) như POST /api/cart
// - Phát hiện rò rỉ bộ nhớ tuyến tính (Linear Memory Leak) tại biến toàn cục userCarts
//   trong server.js cũng như kiểm tra độ suy giảm độ trễ (Tail Latency Creep) theo thời gian
//
// Mô hình tải (Stages - Mặc định tổng 30 phút):
// - Ramp-up (1m00s):      Tăng dần lên 50 VUs
// - Steady State (28m00s): Duy trì mức tải liên tục 50 VUs (ENDURANCE_DURATION)
// - Ramp-down (1m00s):    Giảm tải dần về 0 để quan sát RAM có giải phóng hay không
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
const STEADY_DURATION = __ENV.ENDURANCE_DURATION || '28m';

// Workload Mix thực tế giống Baseline: 70% Search, 25% Detail, 5% Cart & Checkout
const WORKLOAD_MIX = {
  browse: 0.70,
  detail: 0.25,
  // Còn lại 5% là chu trình mua hàng đầy đủ (Cart -> Coupon -> Checkout -> My Orders)
};

const KEYWORDS = ['iphone', 'samsung', 'macbook', 'airpods', 'keychron', 'pro', 'tai nghe', 'laptop'];
const FALLBACK_PRODUCTS = [
  { id: 1, name: 'iPhone 15 Pro Max', price: 30000000 },
  { id: 2, name: 'Samsung Galaxy S24 Ultra', price: 28000000 },
  { id: 3, name: 'MacBook Pro M3', price: 45000000 },
  { id: 4, name: 'Tai nghe AirPods Pro 2', price: 6000000 },
  { id: 5, name: 'Ban phim co Keychron Q1', price: 4000000 },
];

// Metadata giỏ hàng (~4 KB/item) mô phỏng thông tin biến thể, khuyến mãi & phiên người dùng
const CART_ITEM_METADATA = 'ESHOP_ENDURANCE_SESSION_ITEM_SPEC_WARRANTY_24M_'.repeat(85);

// Nạp danh sách 501 tài khoản từ users.csv qua SharedArray (Data-driven)
const users = new SharedArray('eshop_users', function () {
  const content = open('../users.csv');
  const lines = content.split('\n').slice(1).filter((l) => l.trim().length > 0);
  return lines.map((line) => {
    const [email, password, id] = line.trim().split(',');
    return { email, password, id: parseInt(id, 10) };
  });
});

// Custom Metrics theo dõi độ trễ & giao dịch theo thời gian
const searchLatencyTrend = new Trend('endurance_search_latency_ms');
const detailLatencyTrend = new Trend('endurance_detail_latency_ms');
const checkoutLatencyTrend = new Trend('endurance_checkout_latency_ms');
const successfulOrders = new Counter('endurance_orders_total');
const checkoutSuccessRate = new Rate('endurance_checkout_success_rate');
const iterationCounter = new Counter('endurance_iterations_total');

// --------------------------------------------------------------- OPTIONS ---
export const options = {
  scenarios: {
    endurance_soak: {
      executor: 'ramping-vus',
      startVUs: 0,
      stages: [
        { duration: '1m', target: 50 },             // 1 phút tăng tải lên 50 VUs
        { duration: STEADY_DURATION, target: 50 },  // Duy trì ổn định 50 VUs (mặc định 28 phút)
        { duration: '1m', target: 0 },              // 1 phút hạ tải về 0
      ],
      gracefulStop: '30s',
    },
  },
  thresholds: {
    // Cam kết SLO vận hành bền bỉ
    http_req_duration: ['p(95)<500'],
    http_req_failed: ['rate<0.01'],
    checks: ['rate>0.99'],

    'http_req_duration{endpoint:login}': ['p(95)<500'],
    'http_req_duration{endpoint:search}': ['p(95)<500'],
    'http_req_duration{endpoint:product_detail}': ['p(95)<500'],
    'http_req_duration{endpoint:add_to_cart}': ['p(95)<500'],
    'http_req_duration{endpoint:apply_coupon}': ['p(95)<500'],
    'http_req_duration{endpoint:checkout}': ['p(95)<500'],
    'http_req_duration{endpoint:my_orders}': ['p(95)<500'],
  },
  summaryTrendStats: ['avg', 'min', 'med', 'p(90)', 'p(95)', 'p(99)', 'max'],
};

// ----------------------------------------------------------------- SETUP ---
export function setup() {
  console.log(`[Endurance Setup] Khởi tạo bài kiểm tra độ bền (50 VUs, steady=${STEADY_DURATION}, mix 70/25/5) tại ${BASE_URL}...`);
  const res = http.get(`${BASE_URL}/api/products?search=`, { tags: { endpoint: 'setup' } });
  let products = FALLBACK_PRODUCTS;
  try {
    const list = res.json();
    if (Array.isArray(list) && list.length > 0) products = list;
  } catch (_) {}
  console.log(`[Endurance Setup] Sẵn sàng kiểm tra độ bền với ${products.length} sản phẩm và ${users.length} tài khoản.`);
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
  });

  const ok = check(res, {
    '[Login] status 200': (r) => r.status === 200,
    '[Login] có JWT token': (r) => r.json('token') !== undefined,
  });

  if (ok) {
    token = res.json('token');
    const user = res.json('user');
    currentUserId = user ? user.id : 2;
  }
}

const pick = (arr) => arr[Math.floor(Math.random() * arr.length)];

// ----------------------------------------------------- WORKLOAD ACTIONS ---
function actionSearch() {
  const q = Math.random() < 0.25 ? '' : pick(KEYWORDS);
  const start = Date.now();
  const res = http.get(`${BASE_URL}/api/products?search=${encodeURIComponent(q)}`, {
    headers: authHeaders(),
    tags: { endpoint: 'search' },
  });

  searchLatencyTrend.add(Date.now() - start);

  check(res, {
    '[Search] status 200': (r) => r.status === 200,
    '[Search] kết quả hợp lệ': (r) => Array.isArray(r.json()),
  });
}

function actionProductDetail(products) {
  const item = pick(products);
  const start = Date.now();
  const res = http.get(`${BASE_URL}/api/products/${item.id}`, {
    headers: authHeaders(),
    tags: { endpoint: 'product_detail' },
  });

  detailLatencyTrend.add(Date.now() - start);

  check(res, {
    '[Detail] status 200': (r) => r.status === 200,
    '[Detail] đúng ID sản phẩm': (r) => r.json('id') === item.id,
  });
}

function actionCheckoutFlow(products) {
  const item = pick(products);
  const price = item.price || 500000;

  // 1. Add to cart (tác vụ có trạng thái -> tích lũy dần vào userCarts trong server.js)
  const cartRes = http.post(
    `${BASE_URL}/api/cart`,
    JSON.stringify({
      id: item.id,
      name: item.name,
      price: price,
      quantity: 1,
      session_metadata: CART_ITEM_METADATA,
      added_at: Date.now(),
    }),
    { headers: authHeaders(), tags: { endpoint: 'add_to_cart' } }
  );
  check(cartRes, { '[Cart] status 200': (r) => r.status === 200 });

  sleep(0.3);

  // 2. Apply Coupon
  let finalAmount = price;
  if (COUPON_CODE && price >= 300000) {
    const couponRes = http.post(
      `${BASE_URL}/api/apply-coupon`,
      JSON.stringify({ code: COUPON_CODE, total_amount: price, user_id: currentUserId }),
      { headers: authHeaders(), tags: { endpoint: 'apply_coupon' } }
    );
    const couponOk = check(couponRes, {
      '[Coupon] status 200': (r) => r.status === 200,
      '[Coupon] có số tiền giảm': (r) => r.json('discount_amount') !== undefined,
    });
    if (couponOk && couponRes.json('final_amount')) {
      finalAmount = couponRes.json('final_amount');
    }
  }

  sleep(0.3);

  // 3. Checkout
  const startCheckout = Date.now();
  const checkoutRes = http.post(
    `${BASE_URL}/api/checkout`,
    JSON.stringify({
      total_amount: finalAmount,
      shipping_address: '123 Nguyen Trai, Phuong 4, Quan 5, TP.HCM',
    }),
    { headers: authHeaders(), tags: { endpoint: 'checkout' } }
  );
  checkoutLatencyTrend.add(Date.now() - startCheckout);

  const isCheckoutOk = check(checkoutRes, {
    '[Checkout] status 200': (r) => r.status === 200,
    '[Checkout] có orderId': (r) => r.json('orderId') !== undefined,
  });
  checkoutSuccessRate.add(isCheckoutOk);
  if (isCheckoutOk) successfulOrders.add(1);

  // 4. My orders
  const ordersRes = http.get(`${BASE_URL}/api/orders/my-orders`, {
    headers: authHeaders(),
    tags: { endpoint: 'my_orders' },
  });
  check(ordersRes, {
    '[Orders] status 200': (r) => r.status === 200,
    '[Orders] danh sách hợp lệ': (r) => Array.isArray(r.json()),
  });
}

// ------------------------------------------------------------- MAIN LOOP ---
export default function (data) {
  if (isFirstRun) {
    sleep(Math.random() * 5);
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

  iterationCounter.add(1);

  // Think time ngẫu nhiên 1 - 3 giây (tải vận hành bình thường)
  sleep(Math.random() * 2 + 1);
}

// ----------------------------------------------------------- HTML REPORT ---
export function handleSummary(data) {
  return {
    'endurance_report.html': htmlReport(data),
    stdout: textSummary(data, { indent: ' ', enableColors: true }),
  };
}
