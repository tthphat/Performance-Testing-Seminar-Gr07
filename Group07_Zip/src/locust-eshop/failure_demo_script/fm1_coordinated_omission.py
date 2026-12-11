r"""
Failure Mode 1 — Coordinated Omission trong Closed Model (Locust)

Ý tưởng: 2 nhóm VU chạy song song cùng 15 giây
  1. NormalEndpointUser : gọi API thật, phản hồi vài ms  -> bắn được rất nhiều request.
  2. StalledServerUser  : MÔ PHỎNG 1 endpoint bị treo 3 giây (ví dụ SQLite khóa ghi).
     Locust chạy Closed Model: VU phải chờ xong lượt cũ mới bắn lượt mới
     -> mỗi VU chỉ bắn được ~1 request / 3 giây, nhưng Failures vẫn = 0.00%.

Vì EShop chạy local quá nhanh nên không tự treo được; nhóm 2 dùng gevent.sleep(3.0)
rồi tự ghi 1 request có response_time = 3000 ms vào bảng thống kê để mô phỏng đúng triệu chứng.

Chạy demo:
  .\.venv\Scripts\python.exe -m locust -f failure_demo_script/fm1_coordinated_omission.py --headless -u 20 -r 20 -t 15s --host http://127.0.0.1:3000
"""
import gevent
from locust import FastHttpUser, constant, task


class NormalEndpointUser(FastHttpUser):
    weight = 1
    wait_time = constant(0.2)

    @task
    def fast_api(self):
        self.client.get("/api/products/1", name="1. Normal API (goi that, vai ms)")


class StalledServerUser(FastHttpUser):
    weight = 1
    wait_time = constant(0.2)

    @task
    def stalled_api(self):
        # Mô phỏng server treo 3s mới trả 200 OK: VU đứng chờ, KHÔNG gửi thêm request mới
        gevent.sleep(3.0)
        self.environment.events.request.fire(
            request_type="GET",
            name="2. Stalled API (server treo 3s) -> 0% Fail nhung RPS sut",
            response_time=3000,
            response_length=0,
            exception=None,
            context={},
        )
