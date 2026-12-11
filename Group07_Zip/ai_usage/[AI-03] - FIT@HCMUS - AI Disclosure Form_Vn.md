# Biểu mẫu Khai báo Sử dụng AI (AI Disclosure Form)

**Khoa Công nghệ Thông tin (FIT) — Trường Đại học Khoa học Tự nhiên (HCMUS)**  
**Môn học:** CS423 / CSC13003 – Kiểm thử Phần mềm (AI-augmented · 2026)  
**CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0**

---

## 1. Thông tin Môn học & Nhóm Sinh viên

| Mục | Giá trị |
| :--- | :--- |
| **Môn học** | CS423 / CSC13003 – Kiểm thử phần mềm |
| **Mã bài tập** | Seminar-T05 |
| **Tên bài tập** | Seminar T05 – Performance Testing (Kiểm thử Hiệu năng trên EShop SUT) |
| **Nhóm thực hiện** | Nhóm 07 (Seminar Nhóm 07) |
| **Cấp độ AI (1–5)** | Cấp 4 |
| **Ngày** | 08/12/2026 |
| **Họ tên sinh viên** | **TRƯƠNG THÀNH PHÁT** (`23120319`)<br>**THÁI THIÊN PHÚ** (`23120327`)<br>**LỤC HOÀNG TUẤN** (`23120393`) |

---

## 2. Câu hỏi Khai báo

### 1. Công cụ AI đã dùng:
- **Antigravity IDE / Antigravity Assistant** (Google DeepMind)
- **Claude 3.7 Sonnet** (Anthropic)
- **OpenAI Codex** (`gpt-6-astra`, `chatgpt-web/gpt-6-sol`, `gpt-6.1-sol`)

### 2. Giai đoạn nào của bài tập có dùng AI:
- [x] **brainstorm** *(lên khung kiến trúc kịch bản kiểm thử hiệu năng, lựa chọn bộ công cụ so sánh Grafana k6, Apache JMeter, Locust và cấu trúc bài báo cáo/slide)*
- [x] **outline** *(xây dựng mục lục báo cáo Seminar, thiết kế 4 kịch bản Smoke / Baseline / Spike / Endurance và tiêu chí SLO)*
- [x] **viết nháp** *(biên soạn sổ tay hướng dẫn thực thi `k6-guide.md`, `jmeter-guide.md`, `locust-guide.md`, báo cáo `SLO_Report.md` và nháp các mục phân tích kỹ thuật)*
- [x] **phản hồi** *(tư vấn xử lý lỗi kỹ thuật trong quá trình chạy tải trên EShop Node.js + SQLite và rà soát độ lệch giữa script với đặc tả API)*
- [x] **sửa chữa** *(hiệu chỉnh payload sai cấu trúc, sửa cơ chế trích xuất JWT động, bật keep-alive và xử lý lỗi thiếu dữ liệu/khóa tài khoản)*
- [x] **code** *(sinh kịch bản kiểm thử tải JavaScript cho k6, XML Test Plan `.jmx` cho JMeter, Python `locustfile` cho Locust, script nạp dữ liệu `seed_users.js` và script giám sát tài nguyên `monitor_server.ps1`)*
- [x] **phân tích dữ liệu** *(tổng hợp số liệu đo đạc P50/P90/P95/P99, throughput, error rate từ kết quả chạy thực tế để đối chiếu bảng SLO và phân tích bottleneck)*
- [ ] thiết kế đồ họa *(ảnh chụp thực nghiệm, biểu đồ Dashboard HTML xuất trực tiếp từ k6/JMeter/Locust và video demo do nhóm tự thực hiện)*

### 3. Prompt / nhiệm vụ chính cho AI:
- **Prompt 1 — Sinh và kiểm duyệt kịch bản Grafana k6 từ HAR & đặc tả API EShop (`A01`–`A09`):**  
  `“I am performance testing an EShop backend (Node.js + SQLite) running at http://localhost:3000 using Grafana k6. Here are the main APIs: POST /api/login, GET /api/products?search=..., GET /api/products/:id, POST /api/apply-coupon, POST /api/checkout, GET /api/orders/my-orders. Write a realistic mixed-workload k6 script for a baseline load of 50 VUs for 5 minutes with distribution: 70% search/list, 25% product detail, and 5% checkout. Include SLO thresholds: P95 < 500ms and error rate < 1%.”`  
  *(Sau đó tiếp tục yêu cầu hiệu chỉnh sang `ai_audited_refined.js`, chuẩn bị dữ liệu Data-Driven `users.csv`, và xây dựng đủ 4 kịch bản `smoke_test.js`, `baseline_load.js`, `spike_test.js`, `endurance_test.js`.)*
- **Prompt 2 — Xây dựng kịch bản Apache JMeter, Record & Playback và phân tích số liệu (`A10`–`A11`, `A25`–`A37`):**  
  `“Thiết kế bộ kịch bản JMeter (.jmx) cho EShop SUT gồm smoke_test.jmx, baseline_load.jmx, spike_test.jmx, recording_template.jmx kèm CSV Data Set Config (users.csv), trích xuất JWT Token (JSON PostProcessor), Response/JSON Path Assertions; hỗ trợ đối chiếu bảng chỉ số SLO và phân tích nguyên nhân gốc rễ lỗi đo tải.”`
- **Prompt 3 — Tư vấn, xây dựng và kiểm chứng kịch bản Locust (`A12`–`A24`):**  
  `“Xây dựng bộ kịch bản Locust bằng Python (common.py, smoke_test.py, baseline_load.py, spike_test.py, endurance_test.py) tương đương workload 70/25/5 trên EShop, thiết kế cơ chế cấp phát tài khoản account_pool() từ CSV và hàm kiểm tra phản hồi checked() để phát hiện lỗi nghiệp vụ.”`

### 4. Phần cụ thể AI đóng góp & Phần nhóm sinh viên tự thực hiện:
- **AI hỗ trợ:** Phân tích cấu trúc HTTP request từ `eshop_session.har` và `api_specification.md`; sinh bản nháp các kịch bản tải cho Grafana k6 (`.js`), Apache JMeter (`.jmx`) và Locust (`.py`); đề xuất script seed `users.csv`, script giám sát CPU/RAM `monitor_server.ps1` và hỗ trợ biên soạn tài liệu hướng dẫn, bảng tổng hợp số liệu.
- **Nhóm sinh viên tự thực hiện:**
  - **Trương Thành Phát (`23120319`):** Phụ trách Grafana k6 (`A01`–`A11`), thu thập tệp `eshop_session.har`, rà soát sửa lỗi payload `ai_generated_raw.js` (đổi `shippingAddress` sang `shipping_address`, bổ sung `total_amount` và luồng `/api/cart`), thực thi toàn bộ 4 kịch bản Smoke/Baseline/Spike/Endurance trên `localhost:3000`, giám sát CPU/RAM, viết Phần II, Phần IX và rà soát hoàn thiện báo cáo.
  - **Thái Thiên Phú (`23120327`):** Phụ trách Apache JMeter (`A25`–`A37`), thực hiện Record & Playback, chạy thực nghiệm các kịch bản JMeter trên EShop SUT, xuất HTML Dashboard, đối chiếu bảng SLO, viết Phần III (SUT EShop), Phần VI (So sánh 3 công cụ) và Phần VII (Phân tích Bottleneck & Case Study).
  - **Lục Hoàng Tuấn (`23120393`):** Phụ trách Locust (`A12`–`A24`), rà soát kiểm chứng các sai sót dữ liệu/cấp phát tài khoản và điều kiện oracle (`valid_price()`, `checked()`), chạy thực nghiệm Locust trên EShop, viết Phần II, Phần IV (Thiết kế kiểm thử) và Phần VIII (Đóng góp của AI & Tổng kết).
  - **Cả nhóm:** Tự thực hiện kiểm duyệt toàn bộ `37` artifacts trong `[AI-02] - FIT@HCMUS - AI Audit Report_Vn.md` (`24 VALID`, `11 INCOMPLETE`, `2 INVALID`), thực thi thực nghiệm trên máy cục bộ, quay video demo và hoàn thiện slide thuyết trình.

### 5. Cách rà soát / xác minh đầu ra AI:
1. **Rà soát tĩnh đối chiếu mã nguồn SUT:** Kiểm tra toàn bộ endpoint, HTTP method, payload (`snake_case`), trích xuất JWT Token, dữ liệu `users.csv`, assertions và cấu hình tải đối chiếu trực tiếp với `eshop-sut/backend/server.js`, `database.js` và `api_specification.md`.
2. **Thực thi thực nghiệm tuần tự trên `http://localhost:3000`:** Chạy Smoke Test trước để xác nhận 100% chuỗi 7 API nghiệp vụ vượt qua checkpoints, sau đó mới chạy Baseline (50 VUs), Spike (50 $\rightarrow$ 500 VUs) và Endurance (50 VUs – 30 phút) trên cả 3 công cụ k6, JMeter và Locust.
3. **Kiểm chứng dữ liệu & giới hạn thực nghiệm:** Đối chiếu trực tiếp log chạy thật, file kết quả (`.json`, `.jtl`, HTML Dashboard, `server_hardware_metrics.csv`), ghi nhận trung thực các lỗi phát hiện (`INVALID` / `INCOMPLETE`) và các hạn chế còn tồn tại trong Phần VIII của báo cáo chính và Phụ lục A (`[AI-02]`).

### 6. Trích dẫn (Chuẩn IEEE):
- Google DeepMind. (2026). *Antigravity IDE / Antigravity Assistant* [AI Assistant]. https://antigravity.google
- Anthropic. (2026). *Claude 3.7 Sonnet* [Large Language Model]. https://www.anthropic.com
- OpenAI. (2026). *Codex (gpt-6-astra, gpt-6-sol, gpt-6.1-sol)* [Large Language Model]. https://openai.com

---

## 3. Cam đoan Trung thực

*Bằng việc ký tên dưới đây, chúng em cam đoan thông tin khai báo ở trên là chính xác và đầy đủ. Chúng em hiểu rằng việc không khai báo hoặc khai báo sai lệch về việc dùng AI sẽ bị coi là vi phạm liêm chính học thuật và có thể dẫn đến điểm 0 cho bài Seminar cùng việc bị chuyển lên hội đồng kỷ luật.*

## **Chữ ký**

| Mục | Thông tin |
| :--- | :--- |
| **Họ tên sinh viên (in hoa):** | **TRƯƠNG THÀNH PHÁT** (`23120319`)<br>**THÁI THIÊN PHÚ** (`23120327`)<br>**LỤC HOÀNG TUẤN** (`23120393`) |
| **Nhóm / Lớp:** | Nhóm 07 – Kiểm thử phần mềm (CQ2023) |
| **Môn học:** | CS423 / CSC13003 – Kiểm thử phần mềm |
| **Giảng viên hướng dẫn:** | Thầy Lâm Quang Vũ (Lý thuyết)<br>Thầy Trương Phước Lộc (Thực hành) |
| **Ngày:** | 08/12/2026 |
| **Chữ ký đại diện nhóm:** | Trương Thành Phát — Thái Thiên Phú — Lục Hoàng Tuấn |

## **Tham khảo**

* Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.  
* ISTQB Foundation Level Syllabus (latest version).  
* Hardman, P. (2025). A Post-AI Learning Taxonomy.  
* Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.  
* Perkins, M., Roe, J., & Furze, L. (2025). AI Assessment Scale.  
* Grafana k6 Documentation, Apache JMeter User Manual, Locust Documentation.
