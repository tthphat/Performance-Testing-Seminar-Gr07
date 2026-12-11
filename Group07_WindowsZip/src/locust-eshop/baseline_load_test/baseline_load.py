"""
Kịch bản 2: Baseline Load Test (baseline_load.py) - EShop Performance Testing (Nhóm 07)
- Cấu hình: 50 VUs chạy trong 5 phút trên profile D1 (1,005 sản phẩm, 500 đơn, 1,500 users)
- Mô hình tải: Ramp-up 0 -> 50 VU (30s) -> giữ 50 VU (4 phút) -> Ramp-down về 0 (30s)
- Phân bổ hành vi: 70% tìm kiếm/duyệt danh sách, 25% xem chi tiết, 5% đặt hàng
"""
import os
import sys
from pathlib import Path
from locust import LoadTestShape

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import EShopUser, account_pool

TARGET_VUS = int(os.environ.get("LOCUST_BASELINE_VUS", "50"))
DURATION_SECONDS = int(os.environ.get("LOCUST_BASELINE_SECONDS", "300"))


class BaselineLoadUser(EShopUser):
    abstract = False
    accounts = account_pool(TARGET_VUS)


class BaselineLoadShape(LoadTestShape):
    def tick(self):
        t = self.get_run_time()
        ramp = min(30, max(5, DURATION_SECONDS // 10))
        steady_end = DURATION_SECONDS - ramp

        if t < ramp:
            target = max(1, round(TARGET_VUS * (t / float(ramp))))
            return (target, max(2, round(TARGET_VUS / float(ramp))))
        if t < steady_end:
            return (TARGET_VUS, 10)
        if t < DURATION_SECONDS:
            remaining = max(0, round(TARGET_VUS * (1.0 - (t - steady_end) / float(ramp))))
            return (remaining, max(2, round(TARGET_VUS / float(ramp))))
        return None
