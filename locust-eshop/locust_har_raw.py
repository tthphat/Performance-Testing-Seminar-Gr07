r"""
locust_har_raw.py — Bản kịch bản Locust thô sinh từ eshop_session.har (trước khi review)

Tóm tắt 5 lỗi phát hiện khi review đối chiếu với backend/server.js:
  [LỖI 1] Hardcode 1 tài khoản từ HAR cho mọi VU -> trùng phiên & kẹt giới hạn mã giảm giá.
  [LỖI 2] Dùng HttpUser + time.sleep() chặn gevent; thiếu catch_response=True (lọt lỗi 200 rỗng & giá kiểu str).
  [LỖI 3] POST /api/apply-coupon thiếu total_amount & user_id -> trả về HTTP 400 (fail 100%).
  [LỖI 4] Nhảy cóc qua bước giỏ hàng (POST /api/cart) và bước lưu lượt dùng mã (POST /api/coupon-usage).
  [LỖI 5] POST /api/checkout dùng camelCase, thiếu total_amount -> DB lưu NULL nhưng vẫn trả 200 OK (pass ảo).

Chạy thử (Web UI): .\.venv\Scripts\python.exe -m locust -f locust_har_raw.py --host http://127.0.0.1:3000
"""
import random
import time
from locust import HttpUser, between, task

# [LỖI 1 - Dữ liệu tĩnh] Lấy cứng 1 user duy nhất trong HAR cho cả 50 VUs cùng đăng nhập
USER_EMAIL = "test@eshop.com"
USER_PASS = "Test1234!"
COUPON = "SAVE10"

SEARCH_TERMS = ["iphone", "samsung", "macbook", "airpods", "keychron"]
SAMPLE_IDS = [1, 2, 3, 4, 5]


# [LỖI 2a - Hiệu năng client] Dùng HttpUser thường thay vì FastHttpUser (tốn CPU đơn luồng)
class RawHarShopUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        self.token = None
        resp = self.client.post(
            "/api/login",
            json={"email": USER_EMAIL, "password": USER_PASS},
            name="POST /api/login",
        )
        if resp.status_code == 200:
            self.token = resp.json().get("token")

    @property
    def auth(self):
        return {"Authorization": f"Bearer {self.token}"} if self.token else {}

    @task(70)
    def browse_catalog(self):
        q = "" if random.random() < 0.3 else random.choice(SEARCH_TERMS)
        self.client.get(
            f"/api/products?search={q}",
            headers=self.auth,
            name="GET /api/products?search",
        )

    @task(25)
    def open_detail(self):
        pid = random.choice(SAMPLE_IDS)
        # [LỖI 2b - Thiếu catch_response] Không kiểm tra body JSON:
        # server.js trả 200 {} nếu sai ID, và trả price dạng chuỗi nếu ID chẵn.
        self.client.get(
            f"/api/products/{pid}",
            headers=self.auth,
            name="GET /api/products/:id",
        )

    @task(5)
    def place_order(self):
        pid = random.choice(SAMPLE_IDS)

        # [LỖI 3 - Thiếu field bắt buộc] Chỉ gửi {"code"}, thiếu total_amount và user_id
        # -> server.js dòng 379 từ chối 100% với mã HTTP 400.
        self.client.post(
            "/api/apply-coupon",
            json={"code": COUPON},
            headers=self.auth,
            name="POST /api/apply-coupon",
        )

        # [LỖI 2c - Chặn vòng lặp sự kiện] time.sleep() khóa cứng cả worker gevent
        time.sleep(0.5)

        # [LỖI 4 - Thiếu bước nghiệp vụ] Bỏ quên POST /api/cart (trước khi đặt)
        # và POST /api/coupon-usage (sau khi đặt thành công).

        # [LỖI 5 - Sai schema payload] Gửi camelCase (shippingAddress) & thiếu total_amount
        # -> SQLite ghi NULL vào cột tiền/địa chỉ nhưng API vẫn trả 200 OK (Locust báo xanh giả!).
        payload = {
            "items": [{"productId": pid, "quantity": 1}],
            "couponCode": COUPON,
            "shippingAddress": "227 Nguyen Van Cu, Q5, TP.HCM",
            "paymentMethod": "COD",
        }
        self.client.post(
            "/api/checkout",
            json=payload,
            headers=self.auth,
            name="POST /api/checkout",
        )

        self.client.get(
            "/api/orders/my-orders",
            headers=self.auth,
            name="GET /api/orders/my-orders",
        )
