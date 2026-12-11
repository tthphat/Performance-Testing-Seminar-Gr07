"""
Kịch bản 4: Spike Test (spike_test.py) - EShop Performance Testing (Nhóm 07)
- Cấu hình: 50 -> 500 VUs trong 30s -> giữ đỉnh 2 phút -> hạ về 50 VUs (30s) -> quan sát phục hồi 1 phút (tổng 5 phút)
- Profile dữ liệu: D2 (3,005 sản phẩm, 2,000 đơn, 1,500 users)
- Mục tiêu: Kiểm tra khả năng chịu sốc tải tăng đột biến 10 lần và tốc độ hồi phục sau đỉnh tải
"""
import os
import sys
from pathlib import Path
from locust import LoadTestShape, between

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import EShopUser, account_pool

BASE_VUS = int(os.environ.get("LOCUST_SPIKE_BASE_VUS", "50"))
PEAK_VUS = int(os.environ.get("LOCUST_SPIKE_PEAK_VUS", "500"))


class SpikeTestUser(EShopUser):
    abstract = False
    accounts = account_pool(PEAK_VUS)
    wait_time = between(1.0, 2.5)


class SpikeTestShape(LoadTestShape):
    def tick(self):
        t = self.get_run_time()
        delta = max(1, PEAK_VUS - BASE_VUS)
        rate = max(1, round(delta / 30.0))

        # 0-60s: pre-spike baseline
        if t < 60:
            return (BASE_VUS, max(10, BASE_VUS))
        # 60-90s: surge 50 -> 500 VUs in 30s
        if t < 90:
            target = min(PEAK_VUS, round(BASE_VUS + (t - 60.0) * (delta / 30.0)))
            return (target, rate)
        # 90-210s: sustain 500 VUs peak for 2 minutes
        if t < 210:
            return (PEAK_VUS, rate)
        # 210-240s: ramp-down 500 -> 50 VUs in 30s
        if t < 240:
            target = max(BASE_VUS, round(PEAK_VUS - (t - 210.0) * (delta / 30.0)))
            return (target, rate)
        # 240-300s: recovery observation at 50 VUs
        if t < 300:
            return (BASE_VUS, max(10, BASE_VUS))
        return None
