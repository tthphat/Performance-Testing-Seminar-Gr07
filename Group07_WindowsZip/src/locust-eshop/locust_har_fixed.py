r"""
locust_har_fixed.py — Bản Locust hoàn chỉnh sau khi review & sửa từ locust_har_raw.py

Các chỉnh sửa chính:
  [SỬA 1] Cấp phát tài khoản riêng cho từng VU từ users.csv bằng gevent.queue.Queue.
  [SỬA 2] Đổi sang FastHttpUser + gevent.sleep() + hàm check_json() bật catch_response=True.
  [SỬA 3] Truyền đủ {code, total_amount, user_id} với đơn > 500k (mã STRESS50K) và kiểm tra tiền giảm.
  [SỬA 4] Đi đủ 5 bước đặt hàng: cart -> apply-coupon -> checkout -> coupon-usage -> my-orders.
  [SỬA 5] Chuẩn hóa payload snake_case {total_amount, shipping_address} & đối chiếu lại đơn trong DB.

Chạy Web UI  : .\.venv\Scripts\python.exe -m locust -f locust_har_fixed.py --host http://127.0.0.1:3000
Chạy nhanh   : $env:LOCUST_BASELINE_SECONDS='30'; .\.venv\Scripts\python.exe -m locust -f locust_har_fixed.py --headless --host http://127.0.0.1:3000
"""
import csv
import json
import logging
import math
import os
import random
from pathlib import Path
from urllib.parse import quote_plus
from urllib.request import urlopen

import gevent
from gevent.queue import Empty, Queue
from locust import FastHttpUser, LoadTestShape, between, events, task
from locust.exception import StopUser

ROOT = Path(__file__).resolve().parent
log = logging.getLogger("locust.eshop")

VUS = int(os.environ.get("LOCUST_BASELINE_VUS", "50"))
RUN_SECONDS = int(os.environ.get("LOCUST_BASELINE_SECONDS", "300"))
COUPON_CODE = "STRESS50K"
DISCOUNT_VND = 50_000.0

SEARCH_TERMS = ["iphone", "samsung", "macbook", "tai nghe", "keychron", "Product 0", "Stress"]
CATALOG = []


def is_valid_price(val):
    """Ép kiểu an toàn cho cả int/float lẫn chuỗi số ở các sản phẩm có ID chẵn."""
    if isinstance(val, bool):
        return False
    try:
        n = float(val)
        return math.isfinite(n) and n > 0
    except (TypeError, ValueError):
        return False


# [SỬA 1 - Data-Driven] Đọc users.csv vào Queue để mỗi VU lấy 1 tài khoản độc lập
def build_user_queue(required_vus):
    csv_file = ROOT / "users.csv"
    if not csv_file.exists():
        raise RuntimeError("Thiếu users.csv -> hãy chạy: node seed_data.js --profile D1")

    pool, seen = Queue(), set()
    with csv_file.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            email = (row.get("email") or "").strip()
            pw = (row.get("password") or "").strip()
            if email and pw and email not in seen:
                seen.add(email)
                uid = int(row["id"]) if str(row.get("id", "")).isdigit() else None
                pool.put({"email": email, "password": pw, "id": uid})

    if len(seen) < required_vus:
        raise RuntimeError(f"Cần >= {required_vus} user trong users.csv (hiện có {len(seen)}).")
    return pool


@events.test_start.add_listener
def load_live_catalog(environment, **_kw):
    """Nạp danh sách sản phẩm thật từ Backend một lần trước khi thả VU."""
    global CATALOG
    host = (environment.host or "").rstrip("/")
    if not host:
        return
    try:
        with urlopen(f"{host}/api/products?search=", timeout=10) as resp:
            items = json.loads(resp.read().decode("utf-8"))
        CATALOG = [
            {"id": p["id"], "name": p["name"], "price": float(p["price"])}
            for p in items
            if isinstance(p, dict) and p.get("id") is not None and is_valid_price(p.get("price"))
        ]
        log.info("Đã nạp %d sản phẩm từ Backend.", len(CATALOG))
    except Exception as exc:
        log.error("Không tải được danh mục sản phẩm: %s", exc)
        environment.runner.quit()


# [SỬA 2 - FastHttpUser & Checkpoints] Tăng tốc HTTP client và kiểm tra sâu JSON body
class FixedHarShopUser(FastHttpUser):
    wait_time = between(1.0, 3.0)
    accounts = build_user_queue(VUS)

    def on_start(self):
        self.account = None
        self.user_id = None
        self.auth = {}
        self.last_item = None

        try:
            self.account = self.accounts.get_nowait()
        except Empty:
            raise StopUser()

        gevent.sleep(random.uniform(0, 1.5))  # Tránh 50 VU dồn đăng nhập cùng lúc
        body = self.check_json(
            "POST",
            "/api/login",
            "POST /api/login",
            lambda d: isinstance(d, dict) and bool(d.get("token")),
            json={"email": self.account["email"], "password": self.account["password"]},
        )
        if not body:
            raise StopUser()

        self.auth = {"Authorization": f"Bearer {body['token']}"}
        self.user_id = (body.get("user") or {}).get("id") or self.account["id"]

    def on_stop(self):
        if self.account is not None:
            self.accounts.put(self.account)
            self.account = None

    def check_json(self, method, path, name, check_fn, **kwargs):
        with self.client.request(method, path, name=name, catch_response=True, **kwargs) as res:
            if res.status_code != 200:
                res.failure(f"HTTP {res.status_code}")
                return None
            try:
                data = res.json()
            except (ValueError, TypeError):
                res.failure("Phản hồi không phải JSON hợp lệ")
                return None
            if not check_fn(data):
                res.failure("Sai dữ liệu nghiệp vụ (Silent 200)")
                return None
            res.success()
            return data

    def _random_product(self):
        return random.choice(CATALOG) if CATALOG else {"id": 1, "name": "iPhone 15 Pro Max", "price": 30_000_000.0}

    @task(70)
    def browse_catalog(self):
        q = "" if random.random() < 0.3 else random.choice(SEARCH_TERMS)
        tag = "GET /api/products [list]" if q == "" else "GET /api/products?search"
        self.check_json(
            "GET",
            f"/api/products?search={quote_plus(q)}",
            tag,
            lambda d: isinstance(d, list),
        )

    @task(25)
    def open_detail(self):
        item = self._random_product()
        data = self.check_json(
            "GET",
            f"/api/products/{item['id']}",
            "GET /api/products/:id",
            lambda d: isinstance(d, dict) and d.get("id") == item["id"] and is_valid_price(d.get("price")),
        )
        if data:
            self.last_item = {"id": data["id"], "name": data["name"], "price": float(data["price"])}

    @task(5)
    def place_order(self):
        item = self.last_item or self._random_product()
        price = float(item["price"])
        qty = 1 if price > 500_000 else math.ceil(550_000 / price)
        subtotal = price * qty

        # [SỬA 4a] Bổ sung bước thêm vào giỏ hàng trước khi thanh toán
        cart = self.check_json(
            "POST",
            "/api/cart",
            "POST /api/cart",
            lambda d: isinstance(d, dict) and d.get("message") == "Added to cart",
            headers=self.auth,
            json={"id": item["id"], "name": item["name"], "price": price, "quantity": qty},
        )
        if not cart:
            return
        gevent.sleep(random.uniform(0.3, 0.6))

        # [SỬA 3] Truyền đủ {code, total_amount, user_id} & kiểm tra đúng công thức giảm tiền
        coupon = self.check_json(
            "POST",
            "/api/apply-coupon",
            "POST /api/apply-coupon",
            lambda d: isinstance(d, dict)
            and d.get("success") is True
            and isinstance(d.get("coupon_id"), int)
            and is_valid_price(d.get("final_amount"))
            and math.isclose(float(d["final_amount"]), subtotal - DISCOUNT_VND, abs_tol=0.01),
            headers=self.auth,
            json={"code": COUPON_CODE, "total_amount": subtotal, "user_id": self.user_id},
        )
        if not coupon:
            return
        final_total = float(coupon["final_amount"])
        gevent.sleep(random.uniform(0.3, 0.6))

        # [SỬA 5] Gửi payload snake_case {total_amount, shipping_address} chuẩn backend
        order = self.check_json(
            "POST",
            "/api/checkout",
            "POST /api/checkout",
            lambda d: isinstance(d, dict) and isinstance(d.get("orderId"), int) and d["orderId"] > 0,
            headers=self.auth,
            json={"total_amount": final_total, "shipping_address": "227 Nguyen Van Cu, Q5, TP.HCM"},
        )
        if not order:
            return
        order_id = order["orderId"]

        # [SỬA 4b] Ghi nhận lượt dùng coupon & đối chiếu đơn hàng vừa lưu trong SQLite
        self.check_json(
            "POST",
            "/api/coupon-usage",
            "POST /api/coupon-usage",
            lambda d: isinstance(d, dict) and "message" in d,
            headers=self.auth,
            json={"coupon_id": coupon["coupon_id"]},
        )
        self.check_json(
            "GET",
            "/api/orders/my-orders",
            "GET /api/orders/my-orders",
            lambda rows: isinstance(rows, list)
            and any(
                isinstance(o, dict)
                and o.get("id") == order_id
                and is_valid_price(o.get("total_amount"))
                and math.isclose(float(o["total_amount"]), final_total, abs_tol=0.01)
                for o in rows
            ),
            headers=self.auth,
        )


class BaselineRampShape(LoadTestShape):
    """Tăng tải 30s -> giữ ổn định 50 VUs -> hạ tải 30s."""

    def tick(self):
        t = self.get_run_time()
        ramp = min(30, max(5, RUN_SECONDS // 10))
        hold_end = RUN_SECONDS - ramp
        rate = max(2, round(VUS / float(ramp)))

        if t < ramp:
            return (max(1, round(VUS * t / ramp)), rate)
        if t < hold_end:
            return (VUS, 10)
        if t < RUN_SECONDS:
            return (max(0, round(VUS * (1 - (t - hold_end) / ramp))), rate)
        return None
