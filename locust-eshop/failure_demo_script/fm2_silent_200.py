r"""
Failure Mode 2 — Silent HTTP 200 (Pass ảo khi lỗi nghiệp vụ trên EShop)
Khai thác trực tiếp hành vi thật trong `eshop-sut/backend/server.js` dòng 161:
  `if (!row) return res.status(200).json({});`
Khi gọi sản phẩm không tồn tại (`GET /api/products/999999`), Backend vẫn trả `HTTP 200 OK` kèm `{}` rỗng!

Script chạy song song 2 task trên cùng endpoint `/api/products/999999` để đối chứng ngay trên 1 bảng kết quả:
  - Task A (Mặc định - không dùng catch_response): Báo `0% Failures` (Pass ảo!).
  - Task B (Deep Checkpoint - có catch_response): Bắt trúng `100% Failures (Silent HTTP 200: empty body)`.

Chạy demo:
  .\.venv\Scripts\python.exe -m locust -f failure_demo_script/fm2_silent_200.py --headless -u 10 -r 10 -t 10s --host http://127.0.0.1:3000
"""
from locust import FastHttpUser, between, task


class Silent200DemoUser(FastHttpUser):
    wait_time = between(0.3, 0.7)

    @task(1)
    def naive_status_only(self):
        # Mặc định Locust chỉ đánh fail khi HTTP >= 400 -> bị lừa bởi HTTP 200 {}
        self.client.get(
            "/api/products/999999",
            name="A. Naive GET /api/products/999999 [No body check -> 0% Fail]",
        )

    @task(1)
    def deep_body_checkpoint(self):
        # Dùng catch_response=True kiểm tra sâu dữ liệu JSON bên trong HTTP 200
        with self.client.get(
            "/api/products/999999",
            name="B. Checked GET /api/products/999999 [Deep check -> 100% Fail]",
            catch_response=True,
        ) as res:
            if res.status_code != 200:
                res.failure(f"HTTP {res.status_code}")
            else:
                body = res.json()
                if not isinstance(body, dict) or body.get("id") != 999999:
                    res.failure("Silent HTTP 200: Server trả 200 OK nhưng body rỗng {}")
                else:
                    res.success()
