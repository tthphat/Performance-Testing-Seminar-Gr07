"""
Kịch bản 3: Volume Test (volume_test.py) - EShop Performance Testing (Nhóm 07)
- Cấu hình: Giữ cố định 100 VUs trong 5 phút, chạy lần lượt qua 4 mức dữ liệu D0 -> D1 -> D2 -> D3
  (từ 5 lên 5,005 sản phẩm)
- Mục tiêu: Đánh giá độ trễ, thông lượng, CPU và RAM thay đổi thế nào khi dữ liệu DB phình to
"""
import os
import sys
from pathlib import Path
from locust import LoadTestShape, between

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import EShopUser, account_pool

TARGET_VUS = int(os.environ.get("LOCUST_VOLUME_VUS", "100"))
DURATION_SECONDS = int(os.environ.get("LOCUST_VOLUME_SECONDS", "300"))


class VolumeTestUser(EShopUser):
    abstract = False
    accounts = account_pool(TARGET_VUS)
    wait_time = between(0.3, 0.9)
    stagger_login_max = 0.5
    checkout_step_pause = (0.1, 0.2)


class VolumeTestShape(LoadTestShape):
    def tick(self):
        return (TARGET_VUS, 25) if self.get_run_time() < DURATION_SECONDS else None
