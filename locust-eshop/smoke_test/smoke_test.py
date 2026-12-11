"""
Kịch bản 1: Smoke Test (smoke_test.py) - EShop Performance Testing (Nhóm 07)
- Cấu hình: 10 VUs chạy trong ~20 giây trên profile D1 (1,005 sản phẩm, 1,500 users)
- Mục tiêu: Kiểm tra nhanh toàn bộ API (login, search, detail ID lẻ/chẵn, coupon hết hạn 400,
  cart -> apply-coupon -> checkout -> coupon-usage -> my-orders, users/me) trước khi chạy tải nặng.
"""
import os
import sys
from pathlib import Path
from locust import LoadTestShape, task
from locust.exception import StopUser

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import EShopUser, account_pool

TARGET_VUS = int(os.environ.get("LOCUST_SMOKE_VUS", "10"))


class SmokeTestUser(EShopUser):
    abstract = False
    accounts = account_pool(TARGET_VUS)
    stagger_login_max = 0.5
    checkout_step_pause = (0.1, 0.2)
    tasks = []

    @task
    def smoke_flow(self):
        # 1. Login already executed in on_start()
        # 2. Full catalog list
        products, _ = self.checked(
            "GET",
            "/api/products?search=",
            "GET /api/products [list]",
            lambda d: isinstance(d, list) and len(d) > 0,
        )
        if not products:
            raise StopUser()

        # 3. Keyword search
        self.checked(
            "GET",
            "/api/products?search=iphone",
            "GET /api/products?search",
            lambda d: isinstance(d, list),
        )

        # 4. Product detail: odd & even ID (even ID returns string price - F8)
        odd_id = next((p["id"] for p in products if p["id"] % 2 == 1), products[0]["id"])
        even_id = next((p["id"] for p in products if p["id"] % 2 == 0), None)
        if self.detail(product_id=odd_id) is None:
            raise StopUser()
        if even_id is not None and self.detail(product_id=even_id) is None:
            raise StopUser()

        # 5. Negative coupon path (expected HTTP 400, must not pollute error rate)
        self.apply_expired_coupon(600000)

        # 6. Full positive checkout: STRESS50K -> checkout -> coupon-usage -> my-orders
        self.checkout(force_coupon="valid")

        # 7. Authenticated profile + order history
        self.profile_and_orders()

        raise StopUser()


SmokeTestUser.tasks = [SmokeTestUser.smoke_flow]


class SmokeTestShape(LoadTestShape):
    def tick(self):
        return (TARGET_VUS, TARGET_VUS) if self.get_run_time() < 20 else None
