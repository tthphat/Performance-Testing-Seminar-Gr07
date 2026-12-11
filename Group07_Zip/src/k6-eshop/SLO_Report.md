# BÁO CÁO SLO 1 TRANG (1-PAGE SLO REPORT)
## ĐỀ TÀI T05: PERFORMANCE TESTING – ESHOP SUT (NHÓM 07)

* **Môn học:** Software Testing (CS423 / CSC15003) – Khoa CNTT, ĐHKHTN (FIT@HCMUS)
* **Sinh viên phụ trách:** Trương Thành Phát (MSSV: 23120319) 
* **Công cụ thực nghiệm:** Grafana k6 v2.2.0 (Native Windows CLI)
* **Hệ thống SUT:** EShop (Backend Node.js + SQLite tại `http://localhost:3000`)
* **Ngày thực hiện & cập nhật:** 09/12/2026

---

## 1. Bảng Ma trận Thực thi Kiểm thử (Test Execution Matrix)

| Kịch bản kiểm thử | Cấu hình Virtual Users (VUs) | Thời gian chạy | Tổng HTTP Requests | Thông lượng (Throughput) | Tỷ lệ lỗi (Error Rate) | Tỷ lệ Checks đạt | Trạng thái |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Smoke Test** | 1 VU | 1 phút (1 iter) | 8 reqs | 1.97 req/s | **0.00%** | **100% (13/13)** | **PASS** |
| **2. Baseline Load** | 50 VUs | 5 phút | 7,631 reqs | 25.34 req/s | **0.00%** | **100% (14,926/14,926)** | **PASS** |
| **3. Spike Test** | 50 $\rightarrow$ 1,000 VUs (Flash Sale) | 3m15s | 144,826 reqs | 741.95 req/s | **0.00%** | **100% (116,063/116,063)** | **BREACHED P95** *(0% HTTP Err)* |
| **4. Endurance Test** | 50 VUs (`70/25/5`) | 30 phút | 49,157 reqs | 27.29 req/s | **0.00%** | **100% (96,220/96,220)** | **PASS** *(Slow Leak +15.6 MB)* |

---

## 2. Bảng Đối chiếu Tiêu chuẩn SLO Cam kết (Đối chiếu bài Baseline 50 VUs)

| Tiêu chuẩn SLO | Ngưỡng cam kết (Target SLO) | Kết quả đo thực tế (Actual) | Đánh giá | Ghi chú kỹ thuật |
| :--- | :---: | :---: | :---: | :--- |
| **Độ trễ phản hồi P95 toàn cục** | $\mathbf{< 500\text{ ms}}$ | **2.60 ms** | **PASS** | Vượt xa cam kết (P95 thực tế nhanh hơn 192 lần so với mức trần 500ms). |
| **Tỷ lệ lỗi HTTP (`http_req_failed`)** | $\mathbf{< 1.0\%}$ | **0.00%** (0 / 7,631 reqs) | **PASS** | 100% request đều trả về HTTP 200 thành công. |
| **Thông lượng (Throughput)** | $\mathbf{\ge 20\text{ req/s}}$ | **25.34 req/s** | **PASS** | Đạt 7,631 requests trong 5 phút, vượt 26.7% mức sàn kỳ vọng 20 req/s. |
| **Tải vi xử lý (CPU Backend)** | $\mathbf{< 80\%}$ | **Trung bình 0.14%** (Đỉnh: 0.65%) | **PASS** | Đo đạc thực tế qua 203 mẫu log CSV (`baseline_hw.csv`); Node.js non-blocking I/O tối ưu. |
| **Mức chiếm dụng RAM máy chủ** | $\mathbf{< 300\text{ MB}}$ | **55.55 MB $\rightarrow$ Đỉnh 71.61 MB** | **PASS** | V8 Engine giải phóng bộ nhớ về 60.79 MB sau bài test; không rò rỉ RAM. |

---

## 3. Bảng Chi tiết Hiệu năng theo từng API Endpoint (Baseline 50 VUs)

*Tổng số đơn hàng đặt thành công:* **334 đơn hàng** (Tỷ lệ Checkout thực tế: $5.1\%$ khớp sát mô hình Workload Mix `70/25/5`).

| Tên Endpoint | Phương thức | Số lượt gọi (Count) | P50 (ms) | P90 (ms) | P95 (ms) | P99 (ms) | Max (ms) | Tỷ lệ lỗi |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `POST /api/login` | `POST` | 50 | 1.58 ms | 2.16 ms | 2.34 ms | 18.57 ms | 33.85 ms | 0.00% |
| `GET /api/products?search` | `GET` | 4,631 | 0.89 ms | 1.25 ms | 1.41 ms | 1.93 ms | 12.32 ms | 0.00% |
| `GET /api/products/:id` | `GET` | 1,613 | 0.85 ms | 1.22 ms | 1.37 ms | 2.17 ms | 12.08 ms | 0.00% |
| `POST /api/cart` | `POST` | 334 | 0.87 ms | 1.20 ms | 1.29 ms | 1.75 ms | 4.12 ms | 0.00% |
| `POST /api/apply-coupon` | `POST` | 334 | 1.38 ms | 1.77 ms | 2.08 ms | 3.27 ms | 12.98 ms | 0.00% |
| `POST /api/checkout` | `POST` | 334 | 4.69 ms | 12.67 ms | **13.01 ms** | **13.50 ms** | **13.67 ms** | 0.00% |
| `GET /api/orders/my-orders` | `GET` | 334 | 1.26 ms | 1.66 ms | 1.96 ms | 2.54 ms | 3.13 ms | 0.00% |

> **Nhận xét chuyên sâu:** Endpoint `POST /api/checkout` có độ trễ $P95 = 13.01\text{ ms}$ và $P99 = 13.50\text{ ms}$ (cao gấp $\approx 9$ lần so với các API đọc). Điều này hoàn toàn khớp với lý thuyết kiến trúc: Checkout là thao tác **Ghi đĩa (Disk I/O Write)** vào bảng `orders` của SQLite, phải kích hoạt cơ chế khóa tệp và ghi nhật ký WAL, trong khi các API còn lại là tác vụ Đọc/Ghi bộ nhớ tạm (`SELECT` / In-memory cart) xử lý tức thì dưới $2.5\text{ ms}$.

---

## 4. Phân tích So sánh Năng lực Chịu tải: Baseline (50 VUs) vs Spike Flash Sale (1,000 VUs)

| Chỉ số đo đạc | Baseline Load (50 VUs) | Spike Test (1,000 VUs, 40/10/50) | Tỷ lệ tăng trưởng | Phân tích hành vi hệ thống |
| :--- | :---: | :---: | :---: | :--- |
| **Tổng số HTTP Requests** | 7,631 requests | **144,826 requests** | **$\times 19.0$ lần** | Hệ thống xử lý khối lượng request khổng lồ trong 3 phút 15 giây. |
| **Thông lượng (Throughput)** | 25.34 req/s | **741.95 req/s** | **$\times 29.3$ lần** | Tăng tải gấp 20× VUs với think time ngắn (100–300ms) đẩy áp lực thật lên Event Loop. |
| **Độ trễ P95 toàn cục** | 2.60 ms | **1,712.87 ms** *(Max: 3,103.64 ms)* | **$\times 659$ lần** | **Vỡ trần SLO `< 500 ms` gấp 3.4 lần** (`Breached Thresholds: 1`) dưới đỉnh tải 1,000 VUs. |
| **Độ trễ P95 API Checkout** | 13.01 ms | **1,612.91 ms** *(P99: 1,825.00 ms, Max: 2,417.57 ms)* | **$\times 124$ lần** | Lộ rõ hàng đợi khóa ghi tuần tự SQLite (`Write Lock Serialization`) khi ghi 28,762 đơn. |
| **Số đơn hàng tạo thành công** | 334 đơn hàng | **28,762 đơn hàng** | **$\times 86.1$ lần** | 28,762 đơn hàng được ghi thành công 100% vào `database.sqlite` (`0.00%` lỗi HTTP). |
| **Tỷ lệ lỗi tổng thể** | 0.00% | **0.00%** | Giữ vững 0% | Hệ thống không crash dưới cú sốc 1,000 VUs; CPU hạ về `0%` sau Recovery. |
| **Tải CPU máy chủ (Peak)** | 0.65% *(12 cores)* | **9.09% *(12 cores)* / 109.09% *(1 core Node.js)*** | **Bão hòa 1 core** | Vượt ngưỡng 80% trên 1 nhân đơn luồng Node.js Event Loop + thread I/O libuv. |
| **RAM máy chủ (Peak)** | 71.61 MB | **58.46 $\rightarrow$ 239.17 MB** *(kẹt ở `238.73 MB`)* | **$+180.71\text{ MB}$ ($\times 4.1$)** | RAM phình mạnh và **không giải phóng sau khi hết tải**, vạch trần Memory Leak tại `userCarts`. |

---

## 5. Phân tích Độ bền Dài hạn & Kiểm định Rò rỉ Bộ nhớ (Endurance Test - 30 Phút, Mix 70/25/5)

* **Quy mô thực thi:** 50 VUs chạy liên tục trong 30 phút (1,800 giây) theo Workload Mix thực tế `70%` Search – `25%` Detail – `5%` Cart & Checkout, xử lý **49,157 requests** (Thông lượng: **27.29 req/s**, `42,830` iterations, **`2,092` đơn hàng**).
* **Độ ổn định hiệu năng (Performance Stability):**
  * Tỷ lệ lỗi HTTP giữ vững **0.00%** (0 request thất bại / 49,157).
  * 100% checkpoints thành công (**96,220 / 96,220 passed**, `0` breached thresholds).
  * Độ trễ $P95$ toàn thời gian là **$2.21\text{ ms}$** (P50: $0.95\text{ ms}$, P90: $1.44\text{ ms}$, P99: $12.06\text{ ms}$, Max: $28.52\text{ ms}$); riêng `POST /api/checkout` giữ vững $P95 = 13.16\text{ ms}$ (P99: $14.08\text{ ms}$) — hoàn toàn không xuất hiện hiện tượng suy giảm độ trễ theo thời gian (*No Tail Latency Creep*).
* **Kiểm định Rò rỉ Bộ nhớ (Slow Linear Memory Leak Detection):**
  * Thu thập **902 mẫu log** độc lập từ `endurance_hw.csv` (`00:16:41 → 00:46:58`):
  * CPU trung bình toàn hệ thống (12 cores) duy trì ở mức **$0.21\%$** (đỉnh **$0.65\%$**), tương đương CPU trên 1 core Node.js trung bình **$2.54\%$** (đỉnh **$7.78\%$**).
  * RAM khởi điểm: **$57.37\text{ MB}$** $\rightarrow$ Phút 15: **$69.75\text{ MB}$** $\rightarrow$ Đỉnh ngâm tải: **$78.06\text{ MB}$** $\rightarrow$ Sau khi dừng tải (CPU `0%`): vẫn giữ ở **$73.01\text{ MB}$** (**`+15.64 MB`** không được GC thu hồi, tốc độ rò rỉ ~`+0.52 MB/phút` $\approx$ `+31 MB/giờ`).
  * **Kết luận:** Trong 30 phút mức RAM vẫn an toàn dưới trần `300 MB`, nhưng khi đưa luồng có trạng thái `POST /api/cart` (`2,092` lượt) vào kịch bản Endurance, hệ thống lộ rõ **Slow Memory Leak** tại biến toàn cục `userCarts` trong `server.js` (trùng khớp với phát hiện trong bài Spike `1,000 VUs`).

---

## 6. Kết luận & Khuyến nghị Kiến trúc (Architectural Takeaways)

1. **Kết luận Đánh giá SLO:** Hệ thống EShop **ĐẠT CHUẨN 100% (PASS)** ở tải vận hành chuẩn (Smoke, Baseline 50 VUs, Endurance 30 phút); còn dưới cú sốc **Spike Flash Sale 1,000 VUs**, hệ thống sống sót không crash (`0.00%` lỗi HTTP) nhưng **vỡ trần độ trễ SLO (`P95 = 1,712.87 ms > 500 ms`)**, **bão hòa 1 nhân CPU Node.js (`109.09%`)** và **lộ rõ rò rỉ bộ nhớ `userCarts` (`58.46 → 239.17 MB`, treo ở `238.73 MB` sau tải)**.
2. **Khuyến nghị cho môi trường Production:**
   * Dưới tải Flash Sale `1,000 VUs` với `28,762` lượt ghi đơn hàng, cơ chế khóa ghi đơn luồng (**Single-writer Lock**) của SQLite kết hợp Event Loop đơn luồng Node.js đã đẩy độ trễ `POST /api/checkout` lên `P95 = 1,612.91 ms` (Max `2,417.57 ms`) — cần chuyển sang **PostgreSQL** (Connection Pooling + Read/Write separation), triển khai **Node.js Cluster / horizontal scaling** và **chuyển giỏ hàng `userCarts` ra Redis/DB có TTL** (xóa sau khi checkout) để loại bỏ triệt để Memory Leak.
