# NỘI DUNG SLIDE SEMINAR: PERFORMANCE TESTING & AI-AUGMENTED WORKFLOW

* **Môn học:** Software Testing (Kiểm thử phần mềm) – FIT@HCMUS
* **Chủ đề:** Seminar T05 – Performance Testing & AI-Augmented Workflow
* **GVHD:** ThS. Trương Phước Lộc, ThS. Lâm Quang Vũ
* **Nhóm thực hiện:** Nhóm 07 – Trương Thành Phát (23120319), Thái Thiên Phú (23120327), Lục Hoàng Tuấn (23120393)
* **Hệ thống kiểm thử (SUT):** EShop (Node.js/Express + SQLite)
* **Tổng số slide:** 30 slides (đồng bộ 100% với `Performance_Testing_Slide.pdf`)

---

## MỞ ĐẦU (SLIDE 1 – SLIDE 3)

### Slide 1: Trang bìa — Performance Testing & AI-Augmented Workflow
* **Nhãn mục:** `SOFTWARE TESTING · SEMINAR T05`
* **Tiêu đề:** Performance Testing & AI-Augmented Workflow
* **Phụ đề:** Kiểm thử hiệu năng hiện đại trong kỷ nguyên CI/CD và AI-Augmented Testing
* **Thông tin:**
  - FIT@HCMUS · GVHD: ThS. Trương Phước Lộc, ThS. Lâm Quang Vũ
  - Nhóm 07: Trương Thành Phát, Thái Thiên Phú, Lục Hoàng Tuấn · SUT: EShop (Node.js/Express + SQLite)

---

### Slide 2: Đội ngũ và phân công công việc *(2 / 30)*
* **Nhãn mục:** `NHÂN SỰ & ĐIỀU PHỐI`
* **Tiêu đề:** Đội ngũ và phân công công việc

| Thành viên | Vai trò chính | Phạm vi phụ trách kỹ thuật |
| :--- | :---: | :--- |
| **Thái Thiên Phú** (23120327) | Leader | Apache JMeter, kịch bản JMX đa luồng, khảo sát công cụ truyền thống, báo cáo kỹ thuật tổng hợp |
| **Trương Thành Phát** (23120319) | Member | Grafana k6, prompt sinh mã k6 từ HAR/OpenAPI, AI Code Audit, phân tích vi phạm chỉ số SLO |
| **Lục Hoàng Tuấn** (23120393) | Member | Locust (Python), nghiên cứu và phân tích công cụ Locust tích hợp AI vào kiểm thử, phân tích vi phạm chỉ số SLO. |

* **Quy trình vận hành:** tài liệu, kịch bản test và bộ dữ liệu đồng bộ qua GitHub; quản lý tác vụ liên tục bằng bảng Kanban.

---

### Slide 3: Lộ trình seminar: từ nền tảng lý thuyết đến thực chiến *(3 / 30)*
* **Nhãn mục:** `NỘI DUNG SEMINAR`
* **Tiêu đề:** Lộ trình seminar: từ nền tảng lý thuyết đến thực chiến

1. **01 — I. Khái quát & Lý thuyết:** Sự cố GitHub, P50/P95/P99, Assertion/SLI/SLO & Workload
2. **02 — II. Thiết kế kịch bản EShop:** Luồng 7 bước, Smoke, Baseline, Spike & Endurance
3. **03 — III. Lựa chọn & So sánh công cụ:** Apache JMeter (Test Plan GUI) vs. Grafana k6 (Code-as-Test)
4. **04 — IV. Thực hành Apache JMeter:** Cây Test Plan, thiết kế kịch bản, Demo CLI & Stress Test 300 VUs
5. **05 — V. Thực hành Grafana k6 & AI:** Kiến trúc, HAR-to-k6, DDT/JWT, AI sinh script & 4 lỗi ngầm
6. **06 — VI. Đánh giá kết quả & Điểm nghẽn:** Kết quả k6, đối chiếu JMeter & k6, phân tích điểm nghẽn EShop
7. **07 — VII. Tổng kết & Bài học thực tế:** 5 bài học thực nghiệm EShop & giá trị cốt lõi của Performance Testing

* 7 phần được thiết kế nối tiếp từ sự cố thực tế, cơ sở lý thuyết đến thực nghiệm JMeter & k6 trên hệ thống EShop.

---

## PHẦN I · KHÁI QUÁT & LÝ THUYẾT (SLIDE 4 – SLIDE 9)

### Slide 4: Bài học từ sự cố gián đoạn dịch vụ của GitHub (tháng 02/2020) *(4 / 30)*
* **Phần mở đầu:** `PHẦN I · Khái quát & Lý thuyết`
* **Nhãn mục:** `BÀI HỌC THỰC TẾ`
* **Tiêu đề:** Bài học từ sự cố gián đoạn dịch vụ của GitHub (tháng 02/2020)
* **Tóm tắt:** Chuỗi phản ứng dây chuyền: `mysql1` suy giảm hiệu năng trong 4 đợt liên tiếp; tổng gián đoạn 8 giờ 14 phút.

| Giai đoạn | Diễn biến kỹ thuật |
| :--- | :--- |
| **Đột biến tải** | Tác vụ bảo trì ngầm và tính năng mới gửi dồn dập truy vấn nặng I/O tới Primary DB. |
| **Nghẽn ProxySQL** | Kết nối từ Application Server giữ mở quá lâu, cạn hồ kết nối và vượt giới hạn File Descriptors. |
| **Hiệu ứng tuyết lở** | Người dùng liên tục nhấn F5, tải nhân tạo tăng vọt, `mysql1` tê liệt hoàn toàn. |

* **Dẫn nhập — Khi tính năng đúng 100% vẫn sập trên thực tế:** Một thao tác chạy đúng ở 1 người dùng không đảm bảo hệ thống trụ vững khi tải tăng vọt. Giống EShop, điểm nghẽn vật lý đầu tiên thường nằm ở tầng CSDL.

---

### Slide 5: Kiểm thử hiệu năng trả lời câu hỏi gì? *(5 / 30)*
* **Nhãn mục:** `TƯ DUY KIỂM THỬ`
* **Tiêu đề:** Kiểm thử hiệu năng trả lời câu hỏi gì?
* **Kiểm thử chức năng (Functional Testing):**
  - Xác nhận một thao tác cho kết quả ĐÚNG.
  - Ví dụ trên EShop: Sau khi thực hiện checkout, người mua nhận được mã đơn hàng (`orderId`).
* **Kiểm thử hiệu năng (Performance Testing):**
  - Đo tốc độ, khả năng xử lý và độ ổn định của hệ thống dưới một mức tải xác định.
  - Quan tâm phân bố thời gian phản hồi và tỷ lệ lỗi khi nhiều người cùng truy cập.
* **Phạm vi của nhóm:** Backend EShop — Mô phỏng hành vi người mua, gửi các request tương ứng và đo thời gian phản hồi từ phía công cụ phát tải.
* **Tình huống EShop:** *“Một người có thể đặt hàng thành công. Khi 50 người cùng tìm sản phẩm và mua hàng, hệ thống phản hồi trong bao lâu và bao nhiêu yêu cầu bị lỗi?”*

---

### Slide 6: Các chỉ số hiệu năng cần theo dõi *(6 / 30)*
* **Nhãn mục:** `METRICS CỐT LÕI`
* **Tiêu đề:** Các chỉ số hiệu năng cần theo dõi

| Chỉ số | Ý nghĩa khi đọc kết quả EShop |
| :--- | :--- |
| **Response time (ms)** | Thời gian từ khi gửi request đến khi nhận xong phản hồi. TTFB là thời gian đến khi nhận được byte phản hồi đầu tiên. |
| **P50, P95, P99 (ms)** | Các mốc đọc phân bố thời gian phản hồi. P95 = 4 ms nghĩa là ~95% request phản hồi ≤ 4 ms; P99 = 9 ms nghĩa là ~99% request phản hồi ≤ 9 ms. P99 giúp quan sát nhóm request chậm mà số trung bình (Average) dễ che mất. |
| **Throughput (RPS/TPS)** | RPS là số request ghi nhận mỗi giây. TPS là số giao dịch mỗi giây theo cách nhóm định nghĩa giao dịch. Một lượt mua hàng có thể gửi nhiều request. |
| **Error rate (%)** | Tỷ lệ request bị ghi nhận thất bại. Trong JMeter, một request có thể bị tính lỗi do kết nối, mã phản hồi HTTP hoặc assertion thất bại. |
| **CPU và RAM** | Tài nguyên backend sử dụng trong lúc chịu tải. Đọc cùng P95, RPS và tỷ lệ lỗi tại cùng thời điểm để khoanh vùng nguyên nhân khi hệ thống chậm. |

---

### Slide 7: Dựa vào đâu để kết luận đạt hay trượt? *(7 / 30)*
* **Nhãn mục:** `TIÊU CHÍ ĐÁNH GIÁ HIỆU NĂNG`
* **Tiêu đề:** Dựa vào đâu để kết luận đạt hay trượt?

| Khái niệm | Vai trò trong Kiểm thử Hiệu năng (Khác Kiểm thử Chức năng) | Áp dụng thực tế trên EShop |
| :--- | :--- | :--- |
| **Assertion / Check** *(Tính hợp lệ của mẫu)* | • KHÔNG dùng để kiểm thử logic nghiệp vụ chi tiết hay kết luận Đạt/Trượt cả bài test.<br>• Dùng để phân loại mỗi phản hồi dưới tải là Thành công hay Lỗi ngầm (tránh HTTP 200 ảo), giúp tính đúng Error rate (%) và Effective Throughput. | Kiểm tra phản hồi có mã HTTP 200 (và có `orderId` khi đặt hàng). Nếu DB bị khóa (HTTP 500) hoặc thiếu `orderId`, mẫu đó bị tính vào Error rate. |
| **Chỉ số đo được** *(SLI – Measured Metrics)* | • Không xét 1 request đơn lẻ mà thống kê tập mẫu lớn dưới mức tải & thời lượng xác định.<br>• Gồm Phân vị độ trễ (P50, P95, P99), Thông lượng (RPS/TPS) và Tỷ lệ lỗi (Error rate %). | Ở tải Baseline (50 VUs · 300s · 46.038 request):<br>• JMeter (không nghỉ): 153,84 req/s, P95 = 4 ms, P99 = 9 ms, Lỗi = 12,85%.<br>• k6 (Think time 1–3s): 25,34 req/s, P95 = 2,60 ms, Lỗi = 0,00%. |
| **SLO – Ngưỡng mục tiêu hiệu năng đặt trước** | • Là căn cứ trực tiếp duy nhất để phán quyết hệ thống ĐẠT (Pass) hay TRƯỢT (Fail) về hiệu năng.<br>• Đánh giá bằng cách đối chiếu các chỉ số SLI tổng hợp dưới mức tải cam kết với ngưỡng SLO. | Cam kết ở mức tải chuẩn 50 VUs:<br>• Thời gian phản hồi: `P95 < 500 ms`<br>• Tỷ lệ lỗi (Error rate): `< 1%` (kèm `RPS ≥ 20 req/s`, `CPU < 80%`). |

* **Phán quyết Đạt / Trượt trên Baseline EShop (50 VUs):**
  - Nếu chỉ nhìn `P95 = 4 ms (< 500 ms)`, ta dễ lầm tưởng hệ thống chịu tải tốt.
  - Nhưng ở bài chạy JMeter bắn liên tục, `Error rate = 12,85%` (vượt ngưỡng `SLO < 1%`) do nghẽn khóa ghi SQLite ➔ **ĐẠT độ trễ nhưng TRƯỢT độ ổn định.**
* **Vì sao Kiểm thử Hiệu năng cần kích thước mẫu lớn?**
  - Smoke Test chỉ chạy 1 VU (7 request) để xác nhận thông luồng và đúng kịch bản trước khi phát tải.
  - Baseline chạy 50 VUs (46.038 request) mới đủ cỡ mẫu thống kê để tính phân vị P95, P99 và tỷ lệ lỗi dưới tải một cách đáng tin cậy.

---

### Slide 8: Nhóm biến hành vi người mua thành tải như thế nào? *(8 / 30)*
* **Nhãn mục:** `MÔ HÌNH TẢI`
* **Tiêu đề:** Nhóm biến hành vi người mua thành tải như thế nào?
* **Các khái niệm mô hình tải:**
  - **Virtual User (VU)** là 1 người dùng ảo. **Iteration** là 1 vòng thực hiện kịch bản; **Request** là 1 lần gọi đến EShop (1 vòng có thể phát sinh nhiều request).
  - **Think time** là khoảng nghỉ mô phỏng người mua đọc/thao tác. Trong mô hình tải đóng (JMeter), mỗi thread chờ phản hồi rồi mới tiếp tục: khi phản hồi chậm hơn hoặc nghỉ dài hơn, cùng 50 VUs tạo ra ít request/giây hơn.
  - **Ví dụ minh họa cách tính:** Giả sử 50 VUs, mỗi người hoàn thành 1 vòng trong 5s và mỗi vòng gửi 2 request ➔ Ổn định có ~10 vòng/s, tương đương 20 request/s (tách biệt với số liệu thực nghiệm).
* **Workload 70/25/5 trên EShop:**
  - 70% Tìm kiếm hoặc xem danh sách sản phẩm
  - 25% Xem chi tiết sản phẩm
  - 5% Thực hiện Checkout mua hàng
  - *Lưu ý:* Nhánh checkout gồm nhiều bước gọi API liên tiếp nên tỷ lệ request đo được ở từng API có thể khác với tỷ lệ nhánh 70/25/5.

---

### Slide 9: Chọn loại kiểm thử theo câu hỏi cần trả lời *(9 / 30)*
* **Nhãn mục:** `PHÂN LOẠI KIỂM THỬ`
* **Tiêu đề:** Chọn loại kiểm thử theo câu hỏi cần trả lời

| Loại test | Tình huống trên EShop (Câu hỏi cần trả lời) | Chỉ số cần xem | Ví dụ phần mềm thực tế |
| :--- | :--- | :--- | :--- |
| **Smoke** | Một người thực hiện một lượt mua. Script có đăng nhập, lấy token và tạo đơn được không? | Số lỗi, kết quả assertion, các bước đã chạy. | Kiểm tra nhanh kịch bản trên CI/CD ngay sau mỗi lần deploy bản build mới. |
| **Load / Baseline** | Ở mức tải chuẩn 50 VUs, EShop xử lý nhanh và ổn định đến đâu? | P50/P95/P99, RPS, tỷ lệ lỗi, CPU và RAM. | Sàn Shopee / Tiki vào khung giờ mua sắm cao điểm mỗi tối (20h–22h). |
| **Spike** | Lượng truy cập tăng nhanh từ 50 lên 500 VUs như lúc mở bán. Điều gì xảy ra ở đỉnh tải và sau khi giảm tải? | P95/P99, RPS và lỗi trước – trong – sau đợt tăng tải. So hai giai đoạn có mức tải tương đương để đánh giá phục hồi. | Flash Sale 0h00 ngày 11/11, săn vé Concert, Cổng đăng ký học phần ĐH lúc 8h00. |
| **Endurance / Soak** | Người dùng duyệt sản phẩm liên tục trong thời gian dài. Hiệu năng có giảm dần không? | Xu hướng P95, RPS, lỗi và RAM theo thời gian. | Hệ thống Core Banking ngân hàng, ví MoMo vận hành liên tục 24/7. |
| **Stress** | Tăng tải từng bậc. Từ mức nào EShop bắt đầu vượt ngưỡng chấp nhận? | Bậc tải đầu tiên vi phạm SLO, RPS, tỷ lệ lỗi và tài nguyên ở bậc đó. | Cổng tra cứu điểm thi THPT Quốc gia ngay thời điểm Bộ GD&ĐT công bố điểm. |
| **Volume** | Khi CSDL tích lũy hàng triệu bản ghi sản phẩm/đơn hàng, các truy vấn có bị chậm đi không? | Thời gian thực thi truy vấn (Query Time), Disk I/O, P95/P99 và CPU của CSDL. | Sự cố GitHub (02/2020) hoặc hệ thống E-Commerce tích lũy 50 triệu dòng đơn hàng. |

---

## PHẦN II · THIẾT KẾ KỊCH BẢN ESHOP (SLIDE 10 – SLIDE 13)

### Slide 10: Thiết kế kịch bản kiểm thử trên EShop *(10 / 30)*
* **Phần mở đầu:** `PHẦN II · Thiết kế kịch bản EShop`
* **Nhãn mục:** `THIẾT KẾ KỊCH BẢN`
* **Tiêu đề:** Thiết kế kịch bản kiểm thử trên EShop
* **Phụ đề:** Từ hành trình mua hàng 7 bước đến cấu hình tải cho Smoke, Baseline, Spike, mở rộng Stress/Endurance và ngưỡng SLO.
* **Nội dung chính:**
  1. **Luồng mua hàng trên EShop:** Đăng nhập → Tìm sản phẩm → Xem chi tiết → Thêm vào giỏ → Áp mã giảm giá → Đặt hàng → Xem lại đơn.
  2. **Kịch bản Smoke (1 VU):** Một người dùng thực hiện toàn bộ luồng mua hàng (7 request) để kiểm tra thông luồng.
  3. **Kịch bản tải chuẩn & mở rộng (70/25/5):**
     - Baseline (50 VUs) & Spike (50→500 VUs): 70% tìm kiếm, 25% xem chi tiết, 5% đặt hàng.
     - Mở rộng: Endurance dài hạn (k6) & Stress Test 50→300 VUs trên dữ liệu lớn (JMeter).
  4. **Mục tiêu hiệu năng (SLO):** Thời gian phản hồi P95 dưới 500 ms, tỷ lệ lỗi dưới 1%.
* **Hồ sơ tải qua các kịch bản trên EShop:** Trục tải: Smoke (1 VU · 7 reqs); Baseline (50 VUs); Spike (50→500 VUs); mở rộng Endurance (k6) & Stress 300 VUs (JMeter).

---

### Slide 11: Smoke Test – Kiểm tra luồng mua hàng *(11 / 30)*
* **Nhãn mục:** `KỊCH BẢN SMOKE TEST`
* **Tiêu đề:** Smoke Test – Kiểm tra luồng mua hàng
* **Phụ đề:** Xác nhận kịch bản đăng nhập, trích xuất dữ liệu động và hoàn tất đơn hàng trước khi chạy tải lớn.

| Thành phần | Chi tiết thiết lập & kết quả trên EShop |
| :--- | :--- |
| **Cấu hình** | 1 người dùng ảo, thực hiện 1 lượt mua hàng. |
| **Dữ liệu** | Đọc tài khoản từ CSV, lấy token sau đăng nhập và dùng ID sản phẩm từ kết quả tìm kiếm. |
| **Điểm kiểm tra** | Phản hồi đăng nhập có token, phản hồi đặt hàng có mã đơn `orderId`. |
| **Kết quả** | Hoàn thành 7 request, ghi nhận 0 lỗi. |

* **Chuỗi 7 request hoàn thành trong 1 lượt mua hàng (Smoke Test):**
  `(1) POST /api/login` ➔ `(2) GET /api/products?search=` ➔ `(3) GET /api/products/:id` ➔ `(4) POST /api/cart` ➔ `(5) POST /api/apply-coupon` ➔ `(6) POST /api/checkout` *(nhận `orderId`)* ➔ `(7) GET /api/orders/my-orders`.

---

### Slide 12: Baseline Test – Kiểm tra ở mức tải 50 người dùng *(12 / 30)*
* **Nhãn mục:** `KỊCH BẢN BASELINE`
* **Tiêu đề:** Baseline Test – Kiểm tra ở mức tải 50 người dùng
* **Phụ đề:** Đo tốc độ phản hồi và độ ổn định của EShop ở mức tải chuẩn 50 VUs theo tỷ lệ 70/25/5.

| Thành phần | Chi tiết thiết lập & kết quả trên EShop |
| :--- | :--- |
| **Cấu hình** | 50 người dùng ảo, tăng tải trong 30 giây, chạy trong 300 giây (5 phút); phân bổ 70% tìm kiếm, 25% xem chi tiết, 5% đặt hàng. |
| **Dữ liệu** | Đọc tài khoản từ CSV, lấy token sau đăng nhập để gắn vào Header `Authorization` cho các thao tác tiếp theo. |
| **Điểm kiểm tra** | Phản hồi có mã hợp lệ, đặt hàng có mã đơn `orderId`; đối chiếu SLO: `P95 < 500 ms` và tỷ lệ lỗi `< 1%`. |

---

### Slide 13: Spike Test – Tăng tải từ 50 lên 500 người dùng *(13 / 30)*
* **Nhãn mục:** `KỊCH BẢN SPIKE TEST`
* **Tiêu đề:** Spike Test – Tăng tải từ 50 lên 500 người dùng
* **Phụ đề:** Tăng nhanh lượng người dùng ảo từ 50 lên 500 để quan sát đỉnh tải và đánh giá khả năng phục hồi sau khi hạ tải.

| Thời gian / Hạng mục | Số người dùng ảo / Thông lượng | Giai đoạn & Kết quả thực nghiệm trên EShop |
| :--- | :--- | :--- |
| **0–60 giây** | Tăng lên 50 trong 10 giây đầu, sau đó giữ 50 | Lấy mốc cơ sở trước khi tăng tải |
| **60–90 giây** | 50 → 500 VUs | Bổ sung 450 người dùng ảo trong 30 giây |
| **90–210 giây** | 500 VUs (Đỉnh tải) | Theo dõi P95, P99, RPS và tỷ lệ lỗi ở đỉnh tải |
| **210–240 giây** | Về 50 VUs | So sánh với giai đoạn 50 người dùng ban đầu để đánh giá phục hồi |

---

## PHẦN III · LỰA CHỌN & SO SÁNH CÔNG CỤ (SLIDE 14 – SLIDE 15)

### Slide 14: Hai công cụ thực hành: Apache JMeter và Grafana k6 *(14 / 30)*
* **Phần mở đầu:** `PHẦN III · Lựa chọn & So sánh công cụ`
* **Nhãn mục:** `LỰA CHỌN CÔNG CỤ`
* **Tiêu đề:** Hai công cụ thực hành: Apache JMeter và Grafana k6
* **Phụ đề:** Báo cáo khảo sát 3 công cụ (JMeter, k6, Locust); phần trình diễn tập trung 2 hướng tiếp cận đại diện (GUI Test Plan & Code-as-Test) trên EShop.
* **Apache JMeter — Kiểm thử theo Test Plan (`TEST PLAN GUI & CLI`):**
  - Công cụ mã nguồn mở xây dựng trên nền tảng Java.
  - Thiết kế kịch bản bằng GUI (Thread Group, HTTP Request, Assertions).
  - Hỗ trợ kiểm thử theo dữ liệu CSV và trích xuất dữ liệu động.
  - Thực thi tải bằng Non-GUI CLI và xuất HTML Dashboard phân tích kết quả.
* **Grafana k6 — Kiểm thử bằng mã nguồn (`CODE-AS-TEST JAVASCRIPT`):**
  - Công cụ kiểm thử hiệu năng dùng JavaScript để viết kịch bản.
  - Cấu hình số lượng VUs, thời gian chạy và ngưỡng (Thresholds) bằng mã nguồn.
  - Hỗ trợ dữ liệu CSV (`SharedArray`), kiểm tra phản hồi và đo chỉ số.
  - Phù hợp với Git, CI/CD, tự động hóa và thuận tiện khi kết hợp AI.

---

### Slide 15: Hai cách tiếp cận kiểm thử hiệu năng *(15 / 30)*
* **Nhãn mục:** `SO SÁNH JMETER VÀ K6`
* **Tiêu đề:** Hai cách tiếp cận kiểm thử hiệu năng
* **Phụ đề:** Đối chiếu đặc điểm triển khai giữa Test Plan trực quan (Apache JMeter) và Code-as-Test (Grafana k6).

| Tiêu chí | Apache JMeter | Grafana k6 |
| :--- | :--- | :--- |
| **Xây dựng kịch bản** | GUI và XML `.jmx` | JavaScript (`.js`) |
| **Mô hình VU** | Java Threads | Go Goroutines |
| **Cấu hình tải** | Thread Group | Options và Scenarios |
| **Data-Driven Testing** | CSV Data Set Config | CSV, `SharedArray` |
| **Kiểm tra phản hồi** | Response Assertions | `check()` |
| **Đánh giá SLO** | Assertions và phân tích kết quả | Thresholds |
| **Báo cáo** | HTML Dashboard | CLI, JSON và công cụ tích hợp |
| **Tự động hóa** | CLI, CI/CD | CLI, CI/CD |

* **Nhận xét thực tế trên EShop:**
  - JMeter thuận tiện trong việc quan sát trực quan các thành phần của Test Plan.
  - k6 thuận tiện khi quản lý kịch bản bằng Git và tích hợp quy trình tự động.
  - Cả hai đều thực hiện tốt các kịch bản Smoke, Baseline và Spike trên EShop.
* **Kết luận phương pháp luận:**
  - Hai công cụ có những đặc điểm triển khai khác nhau (GUI Test Plan vs. Code-as-Test).
  - Khi đối chiếu kết quả hiệu năng trên EShop, hai công cụ cần được đánh giá dựa trên cùng điều kiện kiểm thử.

---

## PHẦN IV · THỰC HÀNH APACHE JMETER (SLIDE 16 – SLIDE 19)

### Slide 16: Apache JMeter tổ chức và thực thi kịch bản như thế nào? *(16 / 30)*
* **Phần mở đầu:** `PHẦN IV · Thực hành Apache JMeter`
* **Nhãn mục:** `THỰC HÀNH APACHE JMETER`
* **Tiêu đề:** Apache JMeter tổ chức và thực thi kịch bản như thế nào?

| Thành phần Hiệu năng | Vai trò trong dự án EShop |
| :--- | :--- |
| **Test Plan & Thread Group** | Chứa cấu hình tổng thể; thiết lập số người dùng ảo (VUs) và thời gian chạy tải. |
| **CSV Data Set Config** | Đọc danh sách tài khoản kiểm thử độc lập cho các VUs. |
| **HTTP Request** | Gửi các request mua hàng (Login, Search, Detail, Checkout) đến EShop. |
| **JSON Extractor & Header Manager** | Trích xuất JWT từ phản hồi đăng nhập và gắn vào các request cần xác thực. |
| **Response Assertion & Timer** | Kiểm tra phản hồi HTTP hợp lệ dưới tải và thiết lập thời gian nghỉ (Think Time). |
| **Result Collector (`.jtl`)** | Lưu dữ liệu đo kiểm thử (Latency, RPS, Error) để phân tích và xuất Dashboard. |

* **Điểm cần nhấn mạnh trong kiểm thử hiệu năng với JMeter:** Mỗi Thread trong Thread Group mô phỏng một Virtual User (VU) độc lập, thực hiện các thao tác theo kịch bản tải đã thiết kế và ghi nhận mẫu đo về Result Collector (`.jtl`).

---

### Slide 17: Từ hành vi mua hàng đến Test Plan trên EShop *(17 / 30)*
* **Nhãn mục:** `THIẾT KẾ TEST PLAN JMETER`
* **Tiêu đề:** Từ hành vi mua hàng đến Test Plan trên EShop
* **Phụ đề:** Quy trình 5 bước chuyển hóa hành vi người mua thành kịch bản kiểm thử tải trong Apache JMeter.
  1. **Bước 1 · Dữ liệu:** Sử dụng các tài khoản kiểm thử lưu trong file CSV. Mỗi VU lấy thông tin đăng nhập từ dữ liệu đã chuẩn bị.
  2. **Bước 2 · Xác thực:** Gửi request đăng nhập, nhận JWT và trích xuất token bằng JSON Extractor cho các thao tác cần xác thực.
  3. **Bước 3 · Hành vi:** Workload mục tiêu: 70% tìm kiếm/xem DS · 25% xem chi tiết SP · 5% checkout.
  4. **Bước 4 · Kiểm tra:** Sử dụng Response Assertions để phát hiện các phản hồi không đáp ứng điều kiện mong đợi dưới tải.
  5. **Bước 5 · Kết quả:** Xuất dữ liệu ra file `.jtl` để phân tích thời gian phản hồi (P95, P99), throughput và tỷ lệ lỗi.

---

### Slide 18: Thực thi kiểm thử hiệu năng trên EShop bằng JMeter *(18 / 30)*
* **Nhãn mục:** `DEMO APACHE JMETER`
* **Tiêu đề:** Thực thi kiểm thử hiệu năng trên EShop bằng JMeter
* **Mục tiêu demo:** Minh họa cách nhóm thiết kế, chạy Non-GUI CLI và thu thập kết quả kiểm thử trên EShop.

| Bước thực hiện | Chi tiết thao tác & lệnh thực thi |
| :--- | :--- |
| **Bước 1. Mở Test Plan** | Mở Apache JMeter ➔ Nạp file `baseline_load.jmx` ➔ Giới thiệu Thread Group và các thành phần chính. |
| **Bước 2. Kiểm tra cấu hình tải** | Số người dùng: 50 VUs · Thời gian chạy: 5 phút · Dữ liệu đăng nhập từ CSV · Thao tác: search, product detail, checkout. |
| **Bước 3. Thực thi bằng CLI** | `jmeter -n -t baseline_load.jmx -l results/baseline_demo.jtl` |
| **Bước 4. Quan sát kết quả** | Theo dõi: Tổng số request, Throughput, Response Time, P95 & P99, và Error Rate. |
| **Bước 5. Xuất HTML Dashboard** | `jmeter -g results/baseline_demo.jtl -o results/dashboard_demo` |

* **Lưu ý khi thực hiện Demo JMeter:**
  - Cần chạy lệnh CLI từ đúng thư mục chứa file `.jmx`.
  - Bảo đảm Backend EShop đang hoạt động và cấu hình đúng cổng kết nối trước khi phát tải.

---

### Slide 19: Stress Test — EShop phản ứng như thế nào khi tăng tải? *(19 / 30)*
* **Nhãn mục:** `KẾT QUẢ & ĐÁNH GIÁ JMETER`
* **Tiêu đề:** Stress Test — EShop phản ứng như thế nào khi tăng tải?
* **Bối cảnh:** Bổ sung 1.000 tài khoản và 3.000 sản phẩm cho EShop local; dùng JMeter tăng tải từ 50 lên 300 VUs.

| Chỉ số | 50 VUs | 150 VUs | 300 VUs |
| :--- | :---: | :---: | :---: |
| **Throughput (RPS)** | 78,10 | 84,67 | 86,03 |
| **Response Time trung bình** | 279 ms | 1.367 ms | 3.001 ms |
| **P95** | 529 ms | 1.883 ms | 3.662 ms |
| **P99** | 984 ms | 2.079 ms | 3.771 ms |
| **Error Rate** | 0% | 0% | 0% |

* **Phân tích & Kết luận từ 9.952 request thực nghiệm:**
  - Bối cảnh khác Baseline ban đầu: Đã nạp dữ liệu lớn (1.000 users, 3.000 SP) & điều chỉnh luồng tải nên ở 50 VUs không còn lỗi khóa ghi (0% Error), P95 ở mức 529 ms.
  - Khi tăng 150 → 300 VUs: P95 vọt lên 1.883 ms và 3.662 ms, trong khi Throughput chững ở 84,67 → 86,03 RPS (chạm trần bão hòa local).
  - ➔ **Kết luận:** 0% Error không đồng nghĩa hệ thống đáp ứng tốt yêu cầu hiệu năng.

---

## PHẦN V · THỰC HÀNH GRAFANA K6 & AI (SLIDE 20 – SLIDE 26)

### Slide 20: Grafana k6 — Kiểm thử hiệu năng bằng JavaScript *(20 / 30)*
* **Phần mở đầu:** `PHẦN V · Thực hành Grafana k6 & AI`
* **Nhãn mục:** `THỰC HÀNH GRAFANA K6`
* **Tiêu đề:** Grafana k6 — Kiểm thử hiệu năng bằng JavaScript
* **3 thành phần cốt lõi:**
  1. **JavaScript Runtime:** Thực thi logic kiểm thử do người dùng xây dựng bằng JavaScript (định nghĩa request, dữ liệu và luồng thao tác).
  2. **Virtual Users (Go Goroutines):** Mỗi VU thực hiện các thao tác được mô tả trong script theo cấu hình tải (số lượng VUs, thời lượng hoặc giai đoạn `stages`).
  3. **Metrics & Thresholds:** Thu thập các chỉ số hiệu năng (P50, P95, P99, RPS, Error rate) và tự động đánh giá các ngưỡng (`thresholds`) đã thiết lập.
* **Điểm khác biệt so với Apache JMeter — Lưu trữ thuần mã nguồn (Git-Friendly):** Nhóm có thể lưu toàn bộ logic kiểm thử dưới dạng mã nguồn (`.js`), thuận tiện cho việc chỉnh sửa, review code và quản lý thay đổi bằng Git.

---

### Slide 21: Nhóm xây dựng và cấu hình bài kiểm thử k6 như thế nào? *(21 / 30)*
* **Nhãn mục:** `CẤU TRÚC KỊCH BẢN K6`
* **Tiêu đề:** Nhóm xây dựng và cấu hình bài kiểm thử k6 như thế nào?
* **Phụ đề:** Tổ chức vòng đời kịch bản k6 và thiết lập cấu hình tải kèm ngưỡng hiệu năng (Thresholds).

| Thành phần | Vai trò trong kịch bản k6 |
| :--- | :--- |
| `options` | Cấu hình VUs, thời lượng chạy và `thresholds` |
| `setup()` | Chuẩn bị dữ liệu dùng chung trước khi chạy |
| `default function` | Mô phỏng hành vi lặp lại của các VUs |
| `check()` | Kiểm tra điều kiện phản hồi (status, JSON body) |
| `sleep()` | Tạo khoảng nghỉ (Think Time) giữa các thao tác |
| `teardown()` | Dọn dẹp sau kiểm thử khi cần |

* **Ví dụ cấu hình Baseline trong k6 (`options` & `thresholds`):**
```js
export const options = {
  vus: 50,
  duration: '5m',
  thresholds: {
    http_req_duration: ['p(95)<500'],
    http_req_failed: ['rate<0.01'],
  },
};
```
* **Giải thích cấu hình & Lưu ý đối chiếu:**
  - Tạo 50 người dùng ảo (VUs) và duy trì kiểm thử trong 5 phút.
  - Yêu cầu thời gian phản hồi `P95 < 500 ms` và tỷ lệ request thất bại `< 1%`.
  - *Lưu ý:* Đây là đoạn minh họa cấu hình; khi trình bày kết quả chính thức, nhóm đối chiếu với ngưỡng và mã thực tế của nhóm.

---

### Slide 22: Thu thập luồng thao tác và xây dựng kịch bản ban đầu *(22 / 30)*
* **Nhãn mục:** `RECORD & PLAYBACK`
* **Tiêu đề:** Thu thập luồng thao tác và xây dựng kịch bản ban đầu

| Bước thực hiện | Nội dung thao tác của nhóm trên EShop |
| :--- | :--- |
| **Bước 1. Ghi nhận thao tác** | Mở Chrome DevTools, chuyển đến tab Network và ghi lại phiên thao tác trên EShop. |
| **Bước 2. Thực hiện luồng mua hàng** | Đăng nhập → Tìm kiếm → Xem sản phẩm → Thêm vào giỏ → Áp mã → Checkout → Xem đơn hàng. |
| **Bước 3. Xuất HAR** | Lưu dữ liệu Network dưới định dạng file `eshop_session.har`. |
| **Bước 4. Chuyển HAR thành script** | Sử dụng công cụ chuyển đổi (`HAR-to-k6`) để tạo script k6 ban đầu (Raw Script). |
| **Bước 5. Kiểm tra & chỉnh sửa** | Xử lý các giá trị động như JWT, dữ liệu tài khoản và loại bỏ các bước không cần thiết. |

* **Thông điệp chính về Record & Playback:** Record & Playback giúp thu thập nhanh hành vi thực tế trên trình duyệt, nhưng script tạo ra (Raw Script) bắt buộc phải được điều chỉnh và làm sạch trước khi sử dụng để kiểm thử tải.

---

### Slide 23: Xử lý dữ liệu và xác thực khi nhiều VUs cùng hoạt động *(23 / 30)*
* **Nhãn mục:** `DATA-DRIVEN & CORRELATION`
* **Tiêu đề:** Xử lý dữ liệu và xác thực khi nhiều VUs cùng hoạt động
* **Phụ đề:** Giải quyết 3 bài toán cốt lõi khi hàng trăm VUs cùng đăng nhập và đặt hàng đồng thời trên EShop.

1. **Vấn đề 1 — Tài khoản cố định:**
   - *Vấn đề:* Nếu nhiều VUs cùng dùng 1 tài khoản, dữ liệu đăng nhập và các thao tác mua hàng sẽ ảnh hưởng lẫn nhau.
   - *Giải pháp của nhóm:* Chuẩn bị nhiều tài khoản kiểm thử, lưu thông tin trong file CSV, dùng dữ liệu phù hợp cho từng VU, quản lý dữ liệu dùng chung bằng `SharedArray`.
2. **Vấn đề 2 — JWT thay đổi động (`DYNAMIC CORRELATION`):**
   - Hard-code token khiến script lỗi khi token hết hạn.
   - *Giải pháp:* Gửi Login ➔ Trích xuất JWT ➔ Gắn vào Header:
```js
const token = loginResponse.json('token');
const params = {
  headers: { Authorization: `Bearer ${token}` }
};
```
3. **Vấn đề 3 — HTTP 200 chưa đủ dưới tải:**
   - *Vấn đề:* Dưới tải cao, server quá tải có thể trả về HTTP 200 nhưng body lỗi hoặc thiếu dữ liệu.
   - *Giải pháp Hiệu năng (tránh HTTP 200 ảo):* Dùng hàm `check()` kiểm tra phản hồi có `token` (login) và `orderId` (checkout); phân loại đúng phản hồi lỗi ngầm để không tính nhầm vào Effective Throughput và Error Rate (%).

* **Sơ đồ luồng dữ liệu và xác thực động trên mỗi Virtual User:**
  `CSV (Danh sách tài khoản SharedArray)` ➔ `VU (Nhận tài khoản riêng)` ➔ `Login (POST /api/login)` ➔ `JWT (Trích xuất token động)` ➔ `Search / Product Detail / Checkout (Gắn Bearer JWT + check())`

---

### Slide 24: Ứng dụng AI trong quy trình xây dựng Performance Test *(24 / 30)*
* **Nhãn mục:** `ỨNG DỤNG AI TRONG K6`
* **Tiêu đề:** Ứng dụng AI trong quy trình xây dựng Performance Test

| Giai đoạn | Nội dung thực hiện trong quy trình của nhóm |
| :--- | :--- |
| **1. Input (Đầu vào)** | Cung cấp cho AI: Luồng thao tác người dùng, file HAR, cấu trúc API EShop, yêu cầu workload và ngưỡng hiệu năng (SLO). |
| **2. AI Generation** | AI hỗ trợ tạo bản nháp: Các HTTP request, logic đăng nhập, kiểm tra phản hồi (`check`), cấu hình VUs và thời gian chạy. |
| **3. Review (Rà soát)** | Nhóm kiểm tra trực tiếp script được AI tạo ra để phát hiện các điểm chưa phù hợp với kiểm thử tải. |
| **4. Refinement (Tinh chỉnh)** | Chỉnh sửa các vấn đề liên quan đến dữ liệu (CSV), xác thực động (JWT), thời gian nghỉ (`sleep`) và phân bổ tải. |
| **5. Execution (Thực thi)** | Chạy script đã tinh chỉnh trên EShop để đo lường các chỉ số hiệu năng thực tế. |

* **Thông điệp chính về vai trò của AI và Con người:** AI hỗ trợ xây dựng nhanh khung script, còn nhóm chịu trách nhiệm xác định workload, kiểm tra tính đúng đắn của kịch bản và đánh giá kết quả hiệu năng.

---

### Slide 25: Bốn lỗi ngầm có thể làm sai lệch kết quả kiểm thử *(25 / 30)*
* **Nhãn mục:** `KIỂM TOÁN MÃ AI`
* **Tiêu đề:** Bốn lỗi ngầm có thể làm sai lệch kết quả kiểm thử
* **Phụ đề:** Một kịch bản chạy được chưa chắc đã mô phỏng đúng hành vi người dùng hoặc đo đúng mục tiêu hiệu năng.

| Vấn đề trong mã AI thô | Hậu quả đối với bài kiểm thử hiệu năng | Cách khắc phục của nhóm |
| :--- | :--- | :--- |
| **Hard-code JWT** | Token hết hạn, các request cần xác thực bị thất bại hàng loạt | Trích xuất JWT động từ phản hồi đăng nhập |
| **Dùng một tài khoản cố định** | Dữ liệu và trạng thái giữa các VUs ảnh hưởng lẫn nhau | Sử dụng dữ liệu tài khoản độc lập từ CSV (`SharedArray`) |
| **Thiếu Think Time** | Tạo tải liên tục, không phù hợp hành vi người dùng đã giả định | Cấu hình thời gian nghỉ `sleep()` giữa các thao tác |
| **Chỉ kiểm tra chức năng** | Script có thể báo thành công dù không đáp ứng yêu cầu hiệu năng | Thiết lập `thresholds` và đánh giá theo ngưỡng SLO |

* **Trước chỉnh sửa (chỉ kiểm tra phản hồi đơn lẻ — thiếu ngưỡng SLO):**
```js
http.get(url);
check(response, {
  'status 200': (r) => r.status === 200,
});
```
* **Sau chỉnh sửa (giữ request + `check()` và thêm `thresholds` đánh giá SLO):**
```js
export const options = {
  thresholds: {
    http_req_duration: ['p(95)<500'],
    http_req_failed: ['rate<0.01'],
  },
}; // Kết hợp đầy đủ request & checks cần thiết
```

---

### Slide 26: Thực thi các kịch bản kiểm thử trên EShop bằng k6 *(26 / 30)*
* **Nhãn mục:** `DEMO GRAFANA K6`
* **Tiêu đề:** Thực thi các kịch bản kiểm thử trên EShop bằng k6
* **Mục tiêu:** Trình bày quy trình chạy 4 kịch bản kiểm thử bằng CLI và đánh giá kết quả trực tiếp.

| Bước thực hiện | Lệnh CLI (tại thư mục `k6-eshop`) | Mục tiêu & Nội dung thực hiện |
| :--- | :--- | :--- |
| **Bước 1 — Smoke Test** | `k6 run smoke_test/smoke_test.js` | Chạy 1 VU (8 request) xác nhận thông luồng script & correlation trước khi phát tải (không xét phân vị SLO trên 8 mẫu). |
| **Bước 2 — Baseline Load Test** | `k6 run baseline_load_test/baseline_load.js` | Chạy mức tải thông thường với 50 VUs duy trì trong 5 phút để đo P95, P99 và đánh giá SLO. |
| **Bước 3 — Spike Test** | `k6 run spike_test/spike_test.js` | Tăng vọt 50 → 1.000 VUs (Flash Sale 40/10/50) để ép bão hòa Event Loop, SQLite Write Lock & RAM. |
| **Bước 4 — Endurance Test** | `k6 run endurance_test/endurance_test.js` | Duy trì tải trong thời gian dài để quan sát sự ổn định của hệ thống theo thời gian. |
| **Bước 5 — Phân tích kết quả** | Quan sát Summary & Thresholds | Đọc: `http_req_duration`, `http_req_failed`, `http_reqs`, `iterations`, `vus`, `checks` & `thresholds`. |

* **Minh chứng terminal k6 & kết quả Thresholds trực tiếp (tại thư mục `k6-eshop`):**
```text
✓ checks.........................: 100.00%   ✓ http_req_duration..............: avg=1.28ms  p(95)=2.60ms  p(99)=12.13ms  [PASS < 500ms]
✓ http_req_failed................: 0.00%     ✓ http_reqs......................: 7631 (25.34/s) · iterations: 6578 · vus: 50
```

---

## PHẦN VI · ĐÁNH GIÁ KẾT QUẢ & ĐIỂM NGHẼN (SLIDE 27 – SLIDE 29)

### Slide 27: Đánh giá hiệu năng EShop qua các kịch bản k6 *(27 / 30)*
* **Phần mở đầu:** `PHẦN VI · Đánh giá kết quả & Điểm nghẽn`
* **Nhãn mục:** `KẾT QUẢ KIỂM THỬ K6`
* **Tiêu đề:** Đánh giá hiệu năng EShop qua các kịch bản k6
* **Phụ đề:** Tổng hợp mục tiêu đánh giá, chỉ số báo cáo và số liệu thực nghiệm từ các lần chạy k6 của nhóm.
* **4 kịch bản chính:**
  1. **Smoke Test (1 VU):** Mục tiêu xác nhận thông luồng script (8 reqs); chỉ số Checks (13/13), 0 lỗi (không tính SLO phân vị).
  2. **Baseline Test:** Mục tiêu đo hiệu năng dưới tải thông thường; chỉ số P50, P95, P99, RPS, Error Rate.
  3. **Spike Test:** Mục tiêu quan sát khi truy cập tăng đột ngột; chỉ số P95, RPS, Error Rate, Recovery.
  4. **Endurance Test:** Mục tiêu quan sát sự ổn định theo thời gian; chỉ số P95 theo thời gian, Error, CPU/RAM.

| Kịch bản k6 | Số VUs | Tổng Request | Throughput | P95 | P99 | Error Rate | Đánh giá / Kết luận SLO (`P95 < 500 ms`, `Lỗi < 1%`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Smoke** | 1 VU | 8 | 1,97 req/s | — (8 mẫu) | — (8 mẫu) | 0,00% | Thông luồng (8 reqs · 13/13 checks, 0 lỗi) |
| **Baseline** | 50 VUs | 7.631 | 25,34 req/s | 2,60 ms | 12,13 ms | 0,00% | ĐẠT SLO (Độ trễ thấp, 0% lỗi) |
| **Spike** | 50 → 1.000 VUs | 144.826 | 741,95 req/s | 1.712,87 ms | 2.477,69 ms | 0,00% | VỠ P95 (>500 ms) · 0% HTTP Err · Node CPU 109% · RAM Leak 239 MB |
| **Endurance** | 50 VUs (Dài hạn) | 49.157 | 27,29 req/s | 2,21 ms | 12,06 ms | 0,00% | ĐẠT P95 (30p · 70/25/5) · Lộ Slow Leak +15,64 MB (`userCarts`) |

---

### Slide 28: Hai công cụ cho thấy điều gì về hiệu năng EShop? *(28 / 30)*
* **Nhãn mục:** `ĐỐI CHIẾU JMETER & K6`
* **Tiêu đề:** Hai công cụ cho thấy điều gì về hiệu năng EShop?
* **Phụ đề:** So sánh kết quả đo lường thực tế và phân tích nguyên nhân tạo nên sự khác biệt giữa hai công cụ.

| Tiêu chí | Apache JMeter (Thực nghiệm trên EShop) | Grafana k6 (Thực nghiệm trên EShop) |
| :--- | :--- | :--- |
| **Kịch bản & Số VUs** | • Baseline: 50 VUs (chạy 5 phút, bắn liên tục)<br>• Stress Test: 50 → 150 → 300 VUs (1.000 users, 3.000 SP) | • Baseline: 50 VUs (chạy 5 phút, có Think time 1–3s)<br>• Spike Test: 50 → 1.000 → 50 VUs (Flash Sale 3m15s) |
| **P95 & P99** | • Baseline 50 VUs: P95 = 4 ms \| P99 = 9 ms<br>• Stress 50→300 VUs: P95 tăng 529 → 3.662 ms (P99: 3.771 ms) | • Baseline 50 VUs: P95 = 2,60 ms \| P99 = 12,13 ms<br>• Spike 1.000 VUs: P95 = 1.712,87 ms \| P99 = 2.477,69 ms |
| **Throughput** | • Baseline 50 VUs: 153,84 RPS (46.038 request)<br>• Stress: Bão hòa ở 78,10 → 84,67 → 86,03 RPS | • Baseline 50 VUs: 25,34 RPS (7.631 request)<br>• Spike 1.000 VUs: 741,95 RPS (144.826 request) |
| **Error Rate** | • Baseline (bắn liên tục): 12,85% (nghẽn khóa ghi SQLite)<br>• Stress (50–300 VUs): 0% (nhưng độ trễ tăng vọt) | • Baseline (50 VUs): 0,00%<br>• Spike (1.000 VUs): 0,00% (vỡ P95 > 500 ms) |
| **Tài nguyên công cụ phát tải** *(Load Generator Overhead)* | Tốn nhiều RAM/CPU máy phát tải hơn (Java OS Threads) — tách biệt với CPU/RAM của Backend EShop | Tốn rất ít RAM/CPU máy phát tải (Go Goroutines) — giảm nhiễu khi chạy chung máy local với EShop |

* **Giải đáp 4 câu hỏi phân tích & Lưu ý phương pháp luận quan trọng:**
  - Ở Baseline 50 VUs, hai công cụ ghi nhận P95 tương đương (~3–4 ms), nhưng JMeter có RPS cao gấp 6× và lỗi 12,85% do bắn liên tục không có Think Time (1–3s) như k6.
  - *Lưu ý quan trọng:* Kết quả JMeter Stress Test (50–300 VUs) KHÔNG được đối chiếu trực tiếp với Spike Test k6 (50–1.000 VUs) như hai bài kiểm thử tương đương vì khác điều kiện dữ liệu và cách tạo tải; chỉ so sánh về cách triển khai và xu hướng bão hòa.

---

### Slide 29: EShop cần cải thiện điều gì khi lượng truy cập tăng? *(29 / 30)*
* **Nhãn mục:** `ĐIỂM NGHẼN & CẢI TIẾN`
* **Tiêu đề:** EShop cần cải thiện điều gì khi lượng truy cập tăng?
* **Phụ đề:** Từ dấu hiệu bão hòa trong Stress Test JMeter đến các khu vực cần kiểm tra và hướng tối ưu hệ thống.
* **Phát hiện từ Stress Test JMeter & 4 khu vực cần kiểm tra:**
  - *Phát hiện:* Khi VUs tăng 50 → 300, P95 tăng từ 529 ms lên 3.662 ms, Throughput chỉ tăng nhẹ (78,10 → 86,03 RPS), Error Rate = 0% ➔ Kết hợp k6 Spike 1.000 VUs (CPU 1 core Node.js 109,09%, Checkout P95 = 1.612,91 ms, RAM vọt 58,5 → 239,2 MB kẹt 238,7 MB) xác định rõ 3 nút thắt: **Event Loop, SQLite Write Lock & Memory Leak `userCarts`.**
  - *4 khu vực cần kiểm tra:*
    1. Backend Node.js: Theo dõi CPU, RAM và khả năng xử lý đồng thời.
    2. SQLite: Kiểm tra thời gian truy vấn & tranh chấp khi ghi đồng thời.
    3. Máy phát tải (JMeter/k6) & 4. Hạ tầng triển khai (Local vs Thực tế).
* **Hướng cải tiến đề xuất cho hệ thống EShop (5 giải pháp tối ưu & kiểm thử lại):**
  1. Tối ưu truy vấn và bổ sung Index cho CSDL khi cần thiết.
  2. Chuyển giỏ hàng `userCarts` ra Redis/DB có TTL (xóa sau checkout) để triệt tiêu Memory Leak & dùng Cache cho Search/Detail.
  3. Đánh giá CSDL phù hợp hơn (PostgreSQL/MySQL) khi ghi đồng thời tăng.
  4. Tách máy phát tải khỏi Backend trong những lần kiểm thử quy mô lớn.
  5. Thực hiện lại kiểm thử sau tối ưu để đánh giá chính xác hiệu quả.

---

## PHẦN VII · TỔNG KẾT & BÀI HỌC THỰC TẾ (SLIDE 30)

### Slide 30: Nhóm học được gì từ quá trình kiểm thử hiệu năng EShop? *(30 / 30)*
* **Phần mở đầu:** `PHẦN VII · Tổng kết & Bài học thực tế`
* **Nhãn mục:** `TỔNG KẾT SEMINAR`
* **Tiêu đề:** Nhóm học được gì từ quá trình kiểm thử hiệu năng EShop?
* **Phụ đề:** Năm bài học thực tế đúc kết từ quá trình thiết kế kịch bản, thực thi JMeter & k6 và phân tích hiệu năng.
  1. **Dựa trên số liệu thực nghiệm:** Một hệ thống có thể xử lý thành công toàn bộ request (0% Error) nhưng vẫn phản hồi rất chậm khi tải tăng.
  2. **Workload quyết định kết quả:** Số VUs, think time, tỷ lệ thao tác (70/25/5) và dữ liệu thử nghiệm cần được xác định rõ ràng.
  3. **JMeter & k6 bổ trợ nhau:** JMeter hỗ trợ xây dựng Test Plan trực quan; k6 thuận tiện quản lý kịch bản bằng mã nguồn và tự động hóa.
  4. **AI cần được kiểm tra trước khi sử dụng:** Script được AI tạo ra có thể gặp lỗi ngầm về dữ liệu cố định, xác thực JWT, thiếu Think Time hoặc chỉ kiểm tra chức năng mà bỏ quên ngưỡng SLO.
  5. **Thực nghiệm giúp phát hiện suy giảm hiệu năng:** Trong bài Stress Test JMeter, khi tăng từ 50 lên 300 VUs, EShop vẫn xử lý thành công các request nhưng thời gian phản hồi P95 tăng vọt từ 529 ms lên 3.662 ms.
* **Thông điệp kết thúc · Group 07 FIT@HCMUS — Giá trị cốt lõi của Kiểm thử Hiệu năng (Performance Testing):**
  Performance Testing không chỉ giúp xác định hệ thống có chịu được tải hay không, mà còn giúp hiểu cách hiệu năng thay đổi khi lượng người dùng tăng lên và cung cấp cơ sở cho việc cải tiến hệ thống.
