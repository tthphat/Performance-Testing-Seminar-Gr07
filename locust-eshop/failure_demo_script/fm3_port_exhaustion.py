r"""
Failure Mode 3 — Nghẽn cổng mạng máy phát tải (Client-side Ephemeral Port Exhaustion / TIME_WAIT)
Mặc định HTTP Keep-Alive tái sử dụng kết nối TCP. Nếu cấu hình sai hoặc tắt Keep-Alive
(`Connection: close`), mỗi request sẽ mở mới 1 cổng TCP trên máy chạy Locust rồi rơi vào trạng thái
`TIME_WAIT` giữ cổng suốt ~60s trên Windows (~16,384 cổng động), làm độ trễ P95 tăng giả tạo
hoặc văng lỗi kết nối dù CPU/RAM của Backend EShop vẫn rất rảnh.

Chạy demo (10 giây) rồi đếm số cổng TIME_WAIT:
  .\.venv\Scripts\python.exe -m locust -f failure_demo_script/fm3_port_exhaustion.py --headless -u 80 -r 80 -t 10s --host http://127.0.0.1:3000
  (Get-NetTCPConnection -State TimeWait | Where-Object { $_.RemotePort -eq 3000 -or $_.LocalPort -eq 3000 }).Count
"""
from locust import HttpUser, constant, task


class NoKeepAliveUser(HttpUser):
    wait_time = constant(0.02)

    @task
    def churn_tcp_ports(self):
        # Ép đóng TCP socket sau mỗi request để tái hiện hiện tượng tích tụ cổng TIME_WAIT trên Windows
        self.client.get(
            "/api/products/1",
            headers={"Connection": "close"},
            name="GET /api/products/1 [Connection: close -> TIME_WAIT spike]",
        )
