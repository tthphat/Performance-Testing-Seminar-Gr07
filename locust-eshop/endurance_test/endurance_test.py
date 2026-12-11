"""
Kịch bản 6: Endurance / Soak Test (endurance_test.py) - EShop Performance Testing (Nhóm 07)
- Cấu hình: 100 VUs chạy liên tục trong 30 phút (1,800s) trên profile D1 (1,005 sản phẩm, 500 đơn)
- Phân bổ hành vi: 60% tìm kiếm, 20% xem chi tiết, 10% xem tài khoản & đơn hàng, 10% đặt hàng
- Biến môi trường tùy chỉnh: LOCUST_ENDURANCE_VUS=100, LOCUST_ENDURANCE_SECONDS=1800
"""
import os
import sys
from pathlib import Path
from locust import LoadTestShape, task

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import EShopUser, account_pool

TARGET_VUS = int(os.environ.get("LOCUST_ENDURANCE_VUS", "100"))
DURATION_SECONDS = int(os.environ.get("LOCUST_ENDURANCE_SECONDS", "1800"))


class EnduranceTestUser(EShopUser):
    abstract = False
    accounts = account_pool(TARGET_VUS)
    tasks = []

    @task(60)
    def browse(self):
        self.search()

    @task(20)
    def view_detail(self):
        self.detail()

    @task(10)
    def view_profile_orders(self):
        self.profile_and_orders()

    @task(10)
    def buy(self):
        self.checkout()


EnduranceTestUser.tasks = (
    [EnduranceTestUser.browse] * 60
    + [EnduranceTestUser.view_detail] * 20
    + [EnduranceTestUser.view_profile_orders] * 10
    + [EnduranceTestUser.buy] * 10
)


class EnduranceTestShape(LoadTestShape):
    def tick(self):
        t = self.get_run_time()
        ramp = min(30, max(5, DURATION_SECONDS // 10))
        if t < ramp:
            target = max(1, round(TARGET_VUS * (t / float(ramp))))
            return (target, max(2, round(TARGET_VUS / float(ramp))))
        if t < DURATION_SECONDS:
            return (TARGET_VUS, 20)
        return None
