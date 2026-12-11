# BỘ KỊCH BẢN NỘI DUNG SLIDE SEMINAR: PERFORMANCE TESTING
**Môn học:** Software Testing (Kiểm thử phần mềm) – FIT@HCMUS  
**Chủ đề:** T05 - Performance Testing & AI-Augmented Workflow  
**Nhóm thực hiện:** Nhóm 07 (Thái Thiên Phú, Trương Thành Phát, Lục Hoàng Tuấn)
**Hệ thống kiểm thử (SUT):** EShop (Node.js/Express + SQLite)

---

## PHẦN 1: MỞ ĐẦU & TỔNG QUAN SEMINAR

---

### Slide 1: Trang bìa – Báo cáo Seminar Kiểm thử Hiệu năng (Performance Testing)
* **Slide Title**: SEMINAR CHUYÊN ĐỀ: PERFORMANCE TESTING & AI-AUGMENTED WORKFLOW
* **Visual & Layout Suggestion**: Layout trang bìa tối giản, trang trọng. Nền trắng tinh, chữ đen đậm tương phản cao. Logo FIT@HCMUS góc trên bên phải. Chia 2 cột: Cột trái là tên đề tài và phân hệ môn học; Cột phải là thông tin Giảng viên hướng dẫn và Nhóm thực hiện.
* **Slide Content**:
  - **Môn học**: Software Testing (Kiểm thử phần mềm) – Khoa Công nghệ Thông tin, Trường ĐH Khoa học Tự nhiên, ĐHQG-HCM (FIT@HCMUS).
  - **Chủ đề Seminar**: T05 – Kiểm thử Hiệu năng trong kỷ nguyên CI/CD và AI-Augmented Testing.
  - **Giảng viên phụ trách**: ThS. Trương Phước Lộc – ThS. Lâm Quang Vũ.
  - **Nhóm sinh viên thực hiện (Nhóm 07)**:
    - 23120319 – Trương Thành Phát 
    - 23120327 – Thái Thiên Phú 
    - 23120393 – Lục Hoàng Tuấn 
  - **Hệ thống kiểm thử thực nghiệm (SUT)**: Nền tảng thương mại điện tử EShop (Node.js/Express + SQLite).

---

### Slide 2: Đội ngũ & Bảng Phân công Trách nhiệm (Team Responsibility Matrix)
* **Slide Title**: ĐỘI NGŨ THỰC HIỆN & PHÂN CÔNG CÔNG VIỆC TRONG DỰ ÁN
* **Visual & Layout Suggestion**: Bảng ma trận phân công 4 cột (Giai đoạn, Thành viên, Nhiệm vụ chính, Mức độ hoàn thành). Phía dưới có biểu đồ thanh tiến độ ngang thể hiện tỉ lệ đóng góp 100% của 3 thành viên qua 8 Sprint làm việc. Nền trắng, viền bảng đen mảnh, chữ số rõ nét.
* **Slide Content**:
  - **Thái Thiên Phú**: Phụ trách nghiên cứu Apache JMeter, xây dựng kịch bản JMX đa luồng, khảo sát công cụ truyền thống và tổng hợp báo cáo kỹ thuật.
  - **Trương Thành Phát**: Phụ trách Grafana k6, thiết kế Prompt sinh mã k6 từ tệp HAR/OpenAPI, thực hiện AI Code Audit và phân tích số liệu SLO.
  - **Lục Hoàng Tuấn**: Phụ trách triển khai công cụ dự phòng Locust (Python), quay dựng video demo kỹ thuật và biên soạn bài tập Hands-on Lab.
  - **Quản lý quy trình nhóm**: 100% tài liệu, kịch bản test và dữ liệu đo kiểm được đồng bộ qua GitHub Repository và quản lý tác vụ qua Trello.

---

### Slide 3: Mục tiêu & Lộ trình Trình bày (Agenda)
* **Slide Title**: LỘ TRÌNH SEMINAR: TỪ NỀN TẢNG LÝ THUYẾT ĐẾN THỰC CHIẾN HỆ THỐNG
* **Visual & Layout Suggestion**: Bố cục Flowchart nằm ngang hoặc lưới 2x4 khối hộp viền đen trên nền trắng. Mỗi khối có đánh số thứ tự từ 1 đến 7 với các biểu tượng kỹ thuật tối giản.
* **Slide Content**:
  - **1. Lý thuyết & Chỉ số cốt lõi**: Bản chất Performance Testing, Throughput, Phân vị trễ (P50/P95/P99), Concurrency và SLO/SLA.
  - **2. Khảo sát & So sánh công cụ**: Ma trận đánh giá 6 công cụ (k6, JMeter, Locust, Gatling, Artillery, Akamas).
  - **3. Kiến trúc công cụ chủ lực**: Phân tích chuyên sâu Goroutine (k6) vs. OS Thread (JMeter).
  - **4. Thực nghiệm 3 cấp độ trên EShop**: Cài đặt (Smoke), Cơ bản (Baseline 50 VUs), Phức tạp (Spike 500 VUs & Endurance).
  - **5. Ứng dụng AI & Kiểm toán mã**: Quy trình Prompting từ tệp HAR và phát hiện 4 lỗi sai thực tế nghiêm trọng của AI.
  - **6. Đo lường, Đối chiếu SLO & Bottleneck**: Báo cáo số liệu, hiện tượng SQLite Lock Contention và Case Study sập mạng GitHub.
  - **7. Hạn chế công cụ & Bài tập Lab**: Nhận diện Failure Modes (Coordinated Omission, Port Exhaustion) và hướng dẫn thực hành cho lớp.

---

## PHẦN 2: CƠ SỞ LÝ THUYẾT & CÁC CHỈ SỐ CỐT LÕI

---

### Slide 4: Bản chất của Performance Testing vs. Functional Testing
* **Slide Title**: KIỂM THỬ HIỆU NĂNG: VƯỢT RA KHỎI PHẠM VI TÍNH ĐÚNG ĐẮN CHỨC NĂNG
* **Visual & Layout Suggestion**: Bố cục bảng so sánh 2 cột đối xứng (Functional Testing vs. Performance Testing). Nền trắng, cột Functional dùng viền nét đứt, cột Performance dùng viền nét liền đậm để tạo điểm nhấn.
* **Slide Content**:
  - **Câu hỏi cốt lõi**:
    - *Functional Testing*: "Hệ thống có trả về kết quả ĐÚNG theo đặc tả nghiệp vụ không?" (Đúng/Sai logic).
    - *Performance Testing*: "Hệ thống trả kết quả NHANH và ỔN ĐỊNH đến mức nào dưới áp lực tải xác định?"
  - **Khác biệt về môi trường thực thi**: Kiểm thử chức năng thường thực hiện với 1 người dùng đơn lẻ; Kiểm thử hiệu năng khảo sát hành vi tranh chấp tài nguyên (CPU, RAM, DB I/O, Socket) của hàng nghìn người dùng đồng thời.
  - **Hiện tượng lỗi tiềm ẩn**: Một API đăng nhập có thể vượt qua 100% Functional Test Cases nhưng sẽ sập hoàn toàn do cạn kiệt Connection Pool hoặc CPU Throttling khi có 500 yêu cầu/giây.
  - **Vị trí trong vòng đời phần mềm**: Không phải bước kiểm tra phụ ở cuối kỳ, mà là thành phần bắt buộc trong chiến lược Shift-Left Testing và CI/CD Pipeline.

---

### Slide 5: Các Chỉ số Đo lường Cốt lõi (Core Performance Metrics)
* **Slide Title**: BỘ CHỈ SỐ HIỆU NĂNG ĐỊNH LƯỢNG CẦN THU THẬP TRONG MỌI BÀI TEST
* **Visual & Layout Suggestion**: Bố cục dạng lưới 4 thẻ thông tin (Metric Cards). Nền trắng, viền hộp đen, tiêu đề thẻ viết hoa đậm. Mỗi thẻ có: Tên chỉ số, Công thức/Đơn vị, Ngưỡng tiêu chuẩn thông dụng.
* **Slide Content**:
  - **Throughput (Thông lượng - RPS / TPS)**:
    - Số lượng yêu cầu (Requests) hoặc giao dịch nghiệp vụ (Transactions) hệ thống xử lý thành công trong 1 giây.
    - Đơn vị: `req/s` hoặc `trans/s`. Là thước đo năng lực tải tối đa của hệ thống trước khi bão hòa.
  - **Response Time (Thời gian phản hồi)**:
    - Tổng thời gian từ khi client gửi byte dữ liệu đầu tiên đến khi nhận xong byte dữ liệu cuối cùng từ server.
    - Bao gồm: Network Latency (thời gian truyền trên dây) + Server Processing Time (xử lý ứng dụng & DB).
  - **Latency / TTFB (Time to First Byte)**:
    - Khoảng thời gian từ lúc phát request đến lúc client nhận được byte phản hồi đầu tiên. Đo lường trực tiếp độ trễ mạng và thời gian chờ trong hàng đợi web server.
  - **Error Rate (Tỷ lệ lỗi - %)**:
    - Tỷ lệ phần trăm giữa số request thất bại (HTTP 4xx, 5xx, Network Timeout) trên tổng số request gửi đi. Ngưỡng chấp nhận trong điều kiện tải chuẩn thường là $< 1.0\%$.

---

### Slide 6: Phân tích Phân vị Độ trễ (Percentiles P50 / P95 / P99 vs. Average)
* **Slide Title**: VÌ SAO GIÁ TRỊ TRUNG BÌNH (AVERAGE) LÀ "CÚ LỪA" TRONG PERFORMANCE TESTING?
* **Visual & Layout Suggestion**: Biểu đồ phân phối độ trễ hình chuông lệch phải (Skinned Distribution with Long Tail). Bên trái là cột mốc Average và P50, phía đuôi dài bên phải là P95 và P99. Làm nổi bật vùng ngoại lai (Outliers).
* **Slide Content**:
  - **Nhược điểm chết người của Average (Mean)**:
    - Giá trị trung bình làm phẳng và che giấu hoàn toàn các điểm đột biến nghiêm trọng (Outliers).
    - *Ví dụ thực tế*: 99 requests phản hồi trong $10\text{ ms}$, nhưng 1 request bị kẹt $10,000\text{ ms}$ ($10\text{ giây}$). Giá trị Average là $\approx 110\text{ ms}$ (cho cảm giác an toàn giả tạo), nhưng thực tế đã có khách hàng chờ tới 10 giây.
  - **Bản chất của các mốc Phân vị (Percentiles)**:
    - **P50 (Median - Trung vị)**: $50\%$ người dùng có trải nghiệm thời gian phản hồi nhỏ hơn hoặc bằng giá trị này. Thể hiện trạng thái phổ biến nhất của hệ thống.
    - **P90 / P95 (Chỉ số nghiệm thu chuẩn)**: $90\%$ đến $95\%$ người dùng được phục vụ dưới ngưỡng này. Là chuẩn mực vàng để cam kết chất lượng dịch vụ (SLO).
    - **P99 (Đuôi trễ dài - Tail Latency)**: $1\%$ khách hàng chịu trải nghiệm tồi tệ nhất. Thường là những người dùng rơi đúng vào thời điểm nghẽn khóa ghi Database hoặc máy chủ tạm dừng dọn rác (GC Pause).

---

### Slide 7: Virtual Users, Concurrency & Workload Modeling
* **Slide Title**: BẢN CHẤT MÔ PHỎNG NGƯỜI DÙNG ẢO & MÔ HÌNH HÀNH VI TẢI (WORKLOAD)
* **Visual & Layout Suggestion**: Sơ đồ phân rã chu trình người dùng ảo (VU Lifecycle). Thể hiện rõ khối `Request 1` $\rightarrow$ `Think Time (1-3s)` $\rightarrow$ `Request 2`. Bên cạnh là biểu đồ hình quạt phân chia tỷ lệ hành vi $70\% - 25\% - 5\%$.
* **Slide Content**:
  - **Phân biệt Virtual Users (VUs) và Requests/Second (RPS)**:
    - $100\text{ VUs}$ không có nghĩa là $100\text{ requests/s}$. Nếu mỗi người dùng dừng lại đọc màn hình $2\text{ giây}$ (Think Time), thông lượng thực tế chỉ là $50\text{ req/s}$.
    - Không có Think Time: Biến kịch bản thành tấn công từ chối dịch vụ (DDoS) nhân tạo, không phản ánh hành vi người dùng thật.
  - **Mô hình tải thực tế (Realistic Workload Model 70–25–5 trên EShop)**:
    - **70% Browse & Search**: Người dùng tìm kiếm và lướt xem danh mục (`GET /api/products?search=...`).
    - **25% Product Detail**: Người dùng xem chi tiết sản phẩm cụ thể (`GET /api/products/:id`).
    - **5% Purchase / Checkout**: Người dùng hoàn tất giao dịch đặt hàng (`POST /api/checkout`).
  - **Ramp-up Period (Giai đoạn gia nhiệt tăng tải)**:
    - Tăng tải từ từ (ví dụ: $0 \rightarrow 50\text{ VUs}$ trong $30\text{ giây}$) giúp hệ thống khởi động bộ biên dịch JIT, thiết lập Connection Pool, tránh sốc tải nguội (Cold Start).

---

### Slide 8: Phân loại các Hình thức Kiểm thử Hiệu năng đã Áp dụng
* **Slide Title**: 5 HÌNH THỨC PERFORMANCE TESTING THỰC HÀNH TRÊN HỆ THỐNG ESHOP
* **Visual & Layout Suggestion**: Bảng tổng hợp ma trận 5 dòng, 4 cột: Loại kiểm thử, Quy mô tải & Thời gian, Mục tiêu kỹ thuật, Kịch bản áp dụng. Nền trắng chữ đen, dòng tiêu đề in đậm có nền xám nhạt tương phản nhẹ.
* **Slide Content**:
  - **1. Smoke Testing (Kiểm thử tải nhẹ / Sanity Check)**:
    - *Quy mô*: 1–2 VUs trong 1 phút.
    - *Mục tiêu*: Xác nhận môi trường mạng, kiểm tra tính đúng đắn của 7 API, cơ chế bóc tách Dynamic Token và Assertions trước khi tăng tải.
  - **2. Baseline Load Testing (Kiểm thử tải cơ sở)**:
    - *Quy mô*: 50 VUs duy trì trong 5 phút (mô hình 70/25/5).
    - *Mục tiêu*: Xác lập bộ chỉ số chuẩn ($P50, P95, \text{RPS}, \text{CPU}, \text{RAM}$) để đối chiếu với mục tiêu cam kết chất lượng (SLO).
  - **3. Spike Testing (Kiểm thử tải đột biến - Flash Sale)**:
    - *Quy mô*: $50 \rightarrow 500\text{ VUs}$ tăng vọt trong $30\text{ giây}$, duy trì đỉnh tải $2\text{ phút}$, hạ tải và quan sát hồi phục $90\text{ giây}$.
    - *Mục tiêu*: Khảo sát khả năng tự phục hồi (Resilience) và kích hoạt giới hạn khóa ghi cơ sở dữ liệu.
  - **4. Endurance / Soak Testing (Kiểm thử độ bền bỉ)**:
    - *Quy mô*: 50 VUs chạy liên tục trong 30 phút.
    - *Mục tiêu*: Giám sát đồ thị RAM tiến trình Node.js nhằm phát hiện rò rỉ bộ nhớ (Memory Leak) và cạn kiệt Socket ngầm.
  - **5. Stress / Limits Testing**: Tìm điểm gãy đổ (Breaking Point) tối đa mà máy chủ bắt đầu trả lỗi từ chối dịch vụ.

---

## PHẦN 3: KHẢO SÁT & MA TRẬN SO SÁNH CÁC CÔNG CỤ

---

### Slide 9: Khảo sát Toàn cảnh Hệ sinh thái Công cụ Kiểm thử Hiệu năng
* **Slide Title**: KHẢO SÁT 6 CÔNG CỤ KIỂM THỬ ĐẠI DIỆN QUA CÁC THẾ HỆ CÔNG NGHỆ
* **Visual & Layout Suggestion**: Sơ đồ phân nhánh hoặc trục thời gian (Evolution Timeline) chia 6 công cụ thành 3 nhóm: Nhóm Truyền thống (JMeter), Nhóm Hiện đại / Code-as-Test (k6, Locust, Gatling, Artillery), Nhóm Tương lai tự hành (Akamas).
* **Slide Content**:
  - **Apache JMeter (Thế hệ 1 - GUI-Driven)**: Chuẩn mực công nghiệp từ năm 1998, dựa trên nền tảng Java JVM. Thế mạnh về giao thức đa dạng và hệ sinh thái Plugin đồ sộ, nhưng nặng nề về tiêu hao tài nguyên.
  - **Grafana k6 (Thế hệ 2 - Developer-Centric & Code-as-Test)**: Viết bằng Go, kịch bản JavaScript ES6+. Thiết kế siêu nhẹ, tối ưu hóa tuyệt đối cho tự động hóa CI/CD và tương thích cao với AI.
  - **Locust (Thế hệ 2 - Pythonic & Event-Driven)**: Viết kịch bản bằng mã Python thuần túy. Cực kỳ linh hoạt khi tùy biến logic nghiệp vụ phức tạp, tích hợp sẵn Web UI trực quan theo thời gian thực.
  - **Gatling & Artillery**: Gatling dựa trên JVM Akka Actor Model cho hiệu năng mạng cực cao; Artillery chạy trên Node.js chuyên trị kiểm thử Microservices & Serverless.
  - **Akamas (Thế hệ 3 - AI/Autonomous Optimization)**: Ứng dụng học tăng cường (Reinforcement Learning) để tự động tinh chỉnh hàng trăm tham số JVM và Kernel nhằm tối ưu hiệu năng.

---

### Slide 10: Ma trận So sánh Kỹ thuật Đa chiều giữa các Công cụ
* **Slide Title**: MA TRẬN SO SÁNH ĐỐI ĐẦU: k6 vs. JMETER vs. LOCUST
* **Visual & Layout Suggestion**: Bảng so sánh ma trận 8 dòng, 4 cột chi tiết. Cột tiêu chí in đậm; các ô dữ liệu có đánh dấu biểu tượng trực quan: `[+]` Ưu điểm vượt trội, `[-]` Nhược điểm/Hạn chế.
* **Slide Content**:

| Tiêu chí Đánh giá | Grafana k6 (Công cụ chính) | Apache JMeter (Truyền thống) | Locust (Dự phòng / Python) |
| :--- | :--- | :--- | :--- |
| **Mô hình Người dùng ảo (VU)** | **Goroutine (Go)**: ~2–4 KB RAM/VU $\rightarrow$ Siêu nhẹ, tạo tải lớn | **Thread-per-VU (Java)**: ~1–2 MB RAM/VU $\rightarrow$ Tốn tài nguyên | **Greenlet (Gevent)**: Nhẹ, bị giới hạn bởi Python GIL |
| **Định nghĩa Kịch bản** | **Code-as-Test (JS ES6+)**: Dễ quản lý phiên bản qua Git | **File XML (.jmx)**: Cồng kềnh, cực khó review mã / diff Git | **Code-as-Test (Python)**: Cú pháp trong sáng, dễ mở rộng |
| **Giao diện Giám sát** | CLI thuần; xuất metrics ra Prometheus/Grafana | Desktop Swing GUI hoàn chỉnh; Báo cáo HTML | Web UI tích hợp sẵn đồ thị real-time |
| **Tự động hóa CI/CD & SLO** | **Native Thresholds**: Dừng pipeline nếu vi phạm SLO | Cần cấu hình Non-GUI CLI và Plugin phân tích | Headless mode, cần tự viết mã kiểm tra ngưỡng |
| **Độ phủ Giao thức** | Web hiện đại: HTTP/1.1, HTTP/2, WebSocket, gRPC | **Đa dạng nhất**: HTTP, JDBC (Database), JMS, FTP, LDAP | Mặc định HTTP; giao thức khác phải tự viết client |
| **Khả năng Kết hợp với AI** | **Rất cao**: Cấu trúc JS gọn, AI dễ sinh mã và kiểm toán | **Kém**: Cấu trúc thẻ XML phức tạp, AI sinh lỗi liên tục | **Cao**: Python rất thân thiện với các mô hình LLM |
| **Kiểm thử Phân tán** | k6 Cloud / k6-operator trên Kubernetes | Master - Slaves qua Java RMI (cấu hình phức tạp) | Master - Workers qua ZeroMQ (cực kỳ đơn giản) |

---

### Slide 11: Chiến lược Phối hợp Công cụ trong Dự án & Tiêu chí Lựa chọn
* **Slide Title**: CÂY QUYẾT ĐỊNH LỰA CHỌN CÔNG CỤ VÀ PHÂN VAI TRONG DỰ ÁN
* **Visual & Layout Suggestion**: Sơ đồ cây quyết định (Decision Tree Flowchart). Các nhánh rẽ dẫn đến quyết định khi nào nên chọn k6, JMeter hoặc Locust dựa trên bối cảnh dự án.
* **Slide Content**:
  - **Chọn Grafana k6 khi**:
    - Dự án hướng tới quy trình DevOps, CI/CD hiện đại (Shift-Left Testing).
    - Hệ thống mục tiêu là Web API, Microservices, RESTful hoặc gRPC.
    - Muốn tận dụng sức mạnh của AI (ChatGPT, Claude) để sinh mã và kiểm toán kịch bản.
  - **Chọn Apache JMeter khi**:
    - Ứng dụng doanh nghiệp truyền thống (Legacy Systems) có kiến trúc tích hợp đa giao thức: bắn tin nhắn JMS, kiểm tra Database qua cổng JDBC, FTP server.
    - Đội ngũ QA quen thuộc với thao tác kéo thả trên giao diện đồ họa (GUI).
  - **Chọn Locust khi**:
    - Ngăn xếp công nghệ của dự án dựa trên Python; kịch bản yêu cầu tính toán thuật toán phức tạp.
    - Cần dựng cụm kiểm thử phân tán (Distributed Cluster) nhanh chóng chỉ bằng dòng lệnh.
  - **Chiến lược phân vai của Nhóm 07**: Sử dụng **k6 làm công cụ chủ lực kết hợp AI**; dùng **JMeter làm mốc đối chiếu truyền thống**; dùng **Locust làm phương án kiểm chứng độc lập**.

---

## PHẦN 4: KIẾN TRÚC & NGUYÊN LÝ HOẠT ĐỘNG CỦA CÔNG CỤ CHÍNH

---

### Slide 12: Kiến trúc Lõi của Grafana k6: Go Engine & Goroutine Model
* **Slide Title**: MỔ XẺ KIẾN TRÚC GRAFANA k6: TỐI ƯU HÓA HIỆU NĂNG MẠNG VỚI GOLANG
* **Visual & Layout Suggestion**: Sơ đồ kiến trúc phân tầng của k6. Tầng trên: Scripting Runtime (Bộ thông dịch Goja JS). Tầng giữa: Go Runtime Scheduler & Goroutine Pool. Tầng dưới: Native Network Stack (TCP/HTTP Sockets) và Metrics Aggregator.
* **Slide Content**:
  - **Lõi thực thi viết bằng Go (Golang)**:
    - Mọi tác vụ nặng về mạng (Network I/O, Socket pooling, Mã hóa TLS, Đồng hồ đo thời gian) được biên dịch trực tiếp ra mã máy gốc (Native Machine Code).
    - Triệt tiêu hoàn toàn hiện tượng "Stop-the-world" do dọn rác bộ nhớ (Garbage Collection Pause) vốn là điểm yếu cố hữu của các công cụ trên nền tảng Java JVM.
  - **Bộ thông dịch Goja JavaScript**:
    - k6 không chạy trên môi trường Node.js hay Chrome V8 (vốn rất ngốn RAM), mà tích hợp Goja – bộ thông dịch ECMAScript thuần viết bằng Go.
    - Kịch bản được đóng gói thành một tệp nhị phân độc lập duy nhất, không yêu cầu cài đặt phụ thuộc (`node_modules`).
  - **Mô hình Goroutine-based VU (User-space Concurrency)**:
    - Mỗi Virtual User trong k6 là một Goroutine siêu nhẹ. Trình điều phối của Go (Go Runtime Scheduler) tự động ghép hàng nghìn Goroutines lên các nhân CPU thực tế.
    - Không làm tiêu tốn CPU máy phát tải vào việc chuyển đổi ngữ cảnh nhân (Kernel Context Switching).

---

### Slide 13: Vòng đời Kịch bản k6 & 3 Trụ cột Tự động hóa
* **Slide Title**: VÒNG ĐỜI THỰC THI (LIFECYCLE) & 3 TRỤ CỘT KIỂM THỬ TRÊN k6
* **Visual & Layout Suggestion**: Sơ đồ vòng đời 4 giai đoạn nằm ngang (Init $\rightarrow$ Setup $\rightarrow$ VU Execution Loop $\rightarrow$ Teardown). Phía dưới là 3 khối hộp đại diện cho 3 trụ cột kỹ thuật bắt buộc theo Rubric môn học.
* **Slide Content**:
  - **4 Giai đoạn Vòng đời k6 (Test Lifecycle)**:
    - `Init Stage`: Đọc file CSV, cấu hình kịch bản (`options`), chạy 1 lần duy nhất khi khởi tạo tiến trình.
    - `Setup Stage`: Chuẩn bị môi trường, sinh dữ liệu dùng chung (chạy 1 lần cho toàn bài test).
    - `VU Default Function`: Thân kịch bản chính, được các VUs lặp đi lặp lại liên tục theo thời gian cấu hình.
    - `Teardown Stage`: Dọn dẹp dữ liệu, đóng kết nối sau khi hoàn thành đợt chạy tải.
  - **3 Trụ cột Tự động hóa bắt buộc (FIT@HCMUS Rubric)**:
    - **1. Record & Playback**: Trích xuất toàn bộ luồng mạng từ trình duyệt thành file `eshop_session.har`, tự động chuyển thành mã k6.
    - **2. Data-Driven Testing (DDT)**: Nạp danh sách người dùng độc lập từ `users.csv` qua module `SharedArray` để tối ưu hóa bộ nhớ.
    - **3. Checkpoints & Assertions**: Nhúng cú pháp `check()` kiểm định tính toàn vẹn dữ liệu JSON và `options.thresholds` tự động phán quyết ĐẠT/HỎNG (Pass/Fail) theo chuẩn SLO.

---

### Slide 14: Kiến trúc Apache JMeter & So sánh Bản chất Concurrency
* **Slide Title**: KIẾN TRÚC APACHE JMETER: SỨC MẠNH ĐA GIAO THỨC VÀ GÁNH NẶNG JVM
* **Visual & Layout Suggestion**: Sơ đồ cây phần tử JMeter Test Plan (Thread Group $\rightarrow$ Samplers $\rightarrow$ Logic Controllers $\rightarrow$ Assertions $\rightarrow$ Listeners). Bên cạnh là hình minh họa trực quan sự tắc nghẽn Context Switching giữa các OS Threads trong máy ảo Java.
* **Slide Content**:
  - **Kiến trúc trên nền Máy ảo Java (JVM Core Engine)**:
    - Toàn bộ Test Plan được biểu diễn dưới dạng cây đối tượng XML (file `.jmx`).
    - Quản lý vòng đời kiểm thử, đồng bộ hóa kết nối và bóc tách dữ liệu đều phụ thuộc vào bộ cấp phát bộ nhớ Heap và cơ chế dọn rác (Garbage Collection) của Java.
  - **Mô hình Concurrency "Thread-per-VU"**:
    - Mỗi người dùng ảo là một Java Thread độc lập được ánh xạ trực tiếp xuống hệ điều hành máy tính.
    - Khi số lượng luồng vượt quá vài trăm, hệ điều hành tiêu hao phần lớn chu kỳ CPU chỉ để lưu/phục hồi thanh ghi CPU giữa các luồng (Kernel Context Switching Overhead).
  - **Thứ tự thực thi nghiêm ngặt trong một chu trình lặp**:
    - `Config Elements` $\rightarrow$ `Pre-Processors` $\rightarrow$ `Timers` $\rightarrow$ `Sampler` $\rightarrow$ `Post-Processors` (JSON Extractor) $\rightarrow$ `Assertions` $\rightarrow$ `Listeners`.
  - **Khuyến cáo sống còn**: Tuyệt đối không chạy tải lớn trên giao diện GUI hoặc bật các Listener ngốn RAM như `View Results Tree` (kích hoạt lỗi sập `java.lang.OutOfMemoryError`).

---

## PHẦN 5: THIẾT KẾ HỆ THỐNG THỬ NGHIỆM (SUT) & HƯỚNG DẪN DEMO THỰC HÀNH

---

### Slide 15: Hệ thống Kiểm thử EShop & Chuỗi 7 API Nghiệp vụ Mua hàng
* **Slide Title**: HỆ THỐNG MỤC TIÊU ESHOP VÀ LUỒNG NGHIỆP VỤ KHÉP KÍN
* **Visual & Layout Suggestion**: Sơ đồ kiến trúc ứng dụng EShop 3 tầng (Frontend React $\rightarrow$ Backend Express.js tại cổng 3000 $\rightarrow$ Database SQLite). Phía dưới là Flowchart kết nối chuỗi 7 API từ Đăng nhập đến Tra cứu đơn hàng.
* **Slide Content**:
  - **Kiến trúc Hệ thống (System Under Test - SUT)**:
    - *Backend API*: Nền tảng Node.js / Express.js đơn luồng bất đồng bộ (Non-blocking Event Loop), xử lý RESTful API tại `http://localhost:3000`.
    - *Cơ sở dữ liệu*: SQLite (`database.sqlite`) – RDBMS dạng tệp nhúng, áp dụng cơ chế khóa tệp đơn luồng ghi (Single-writer Lock).
  - **Chuỗi 7 API nghiệp vụ mô phỏng chu trình mua hàng khép kín**:
    - 1. `POST /api/login`: Xác thực tài khoản, kiểm tra Bcrypt hash và trả về JSON Web Token (JWT).
    - 2. `GET /api/products?search=phone`: Tìm kiếm và phân trang danh mục sản phẩm.
    - 3. `GET /api/products/:id`: Truy vấn thông tin chi tiết một mặt hàng cụ thể.
    - 4. `POST /api/cart`: Khởi tạo phiên giỏ hàng và thêm sản phẩm.
    - 5. `POST /api/apply-coupon`: Áp dụng mã giảm giá (`SAVE10`, `WELCOME`) với ràng buộc `max_uses_per_user = 1`.
    - 6. `POST /api/checkout`: Trừ kho, tính tổng tiền, mở giao dịch ghi đơn hàng vào cơ sở dữ liệu.
    - 7. `GET /api/orders/my-orders`: Truy vấn lịch sử giao dịch để xác nhận đơn hàng thành công.

---

### Slide 16: Hướng dẫn Cài đặt & Cấu hình Môi trường Thực hành Từng bước
* **Slide Title**: HƯỚNG DẪN CÀI ĐẶT & CHUẨN BỊ MÔI TRƯỜNG KIỂM THỬ (STEP-BY-STEP)
* **Visual & Layout Suggestion**: Bố cục 3 bước trực quan (Step 1, Step 2, Step 3) dạng thẻ ngang. Nền trắng chữ đen, kèm các khối lệnh Terminal font chữ `Consolas` viền đen sắc nét.
* **Slide Content**:
  - **Bước 1: Cài đặt Công cụ Kiểm thử (k6 & JMeter)**:
    - *Grafana k6 (Windows Package Manager)*: `winget install k6 --source winget` hoặc `choco install k6`.
    - *Apache JMeter*: Yêu cầu cài đặt sẵn Java JRE/JDK 11+; tải bản zip chính thức từ `jmeter.apache.org`, giải nén và thiết lập biến môi trường `JMETER_HOME`.
  - **Bước 2: Khởi tạo Cơ sở Dữ liệu & Cấp phát Dữ liệu Kiểm thử (Test Data Seeding)**:
    - Chạy script chuẩn bị dữ liệu: `node scripts/seed_users.js`.
    - Tự động chèn **601 tài khoản người dùng độc lập** vào SQLite và xuất dữ liệu ra file `users.csv` (phục vụ Data-driven testing, ngăn chặn hoàn toàn lỗi xung đột mã coupon).
  - **Bước 3: Xác thực Môi trường (Environment Sanity Verification)**:
    - Kiểm tra trạng thái máy chủ EShop: `curl http://localhost:3000/api/products`.
    - Chạy thử bài test siêu nhẹ 1 VU: `k6 run k6-eshop/smoke_test.js`.

---

### Slide 17: Demo 1 – Kịch bản Cơ bản (Record & Playback qua HAR và Smoke Test)
* **Slide Title**: DEMO 1: KỊCH BẢN CƠ BẢN – RECORD & PLAYBACK VÀ SMOKE TESTING
* **Visual & Layout Suggestion**: Ảnh chụp màn hình Chrome DevTools (Tab Network $\rightarrow$ Save all as HAR) đặt cạnh đoạn mã k6 được chuyển đổi. Bố cục 2 nửa màn hình (Split-screen) thể hiện quy trình từ Thao tác tay sang Kịch bản tự động.
* **Slide Content**:
  - **Quy trình Record & Playback chuẩn mực**:
    - Bước 1: Mở trình duyệt Chrome, bật Developer Tools (F12) $\rightarrow$ Tab Network $\rightarrow$ Tích chọn `Preserve log`.
    - Bước 2: Thực hiện thủ công chu trình mua hàng 7 bước trên giao diện Web EShop.
    - Bước 3: Xuất toàn bộ phiên mạng ra tệp `eshop_session.har`.
    - Bước 4: Chuyển đổi tệp HAR thành khung kịch bản k6 tự động qua công cụ chuyên dụng: `npx har-to-k6 eshop_session.har -o k6-eshop/raw_record.js`.
  - **Kịch bản Cấp độ 1: Smoke Test (`smoke_test.js`)**:
    - *Quy mô*: 1 Virtual User (VU), thực thi 1 chu trình tuần tự trong 1 phút.
    - *Mục tiêu*: Xác thực độ thông suốt kết nối HTTP, cấu hình kiểm tra 13 điểm Checkpoints nội dung JSON.
    - *Kết quả nghiệm thu*: **13/13 Checks Passed (100%)**, tỷ lệ lỗi HTTP $0.00\%$, độ trễ trung bình $P95 = 10.0\text{ ms}$. Kịch bản sẵn sàng 100% để tăng tải.

---

### Slide 18: Demo 2 – Kịch bản Nâng cao: Dynamic Correlation & SharedArray DDT
* **Slide Title**: DEMO 2: KỊCH BẢN NÂNG CAO – DATA-DRIVEN, TƯƠNG QUAN ĐỘNG & DEEP CHECKPOINTS
* **Visual & Layout Suggestion**: Sơ đồ luồng tương quan dữ liệu động (Data Correlation Flow). Mũi tên bóc tách JWT từ Response của Login đưa vào Header của Checkout; Mũi tên từ `users.csv` nạp vào `SharedArray`. Code snippets nổi bật các hàm trọng yếu.
* **Slide Content**:
  - **1. Tương quan Dữ liệu Động (Dynamic Token Correlation)**:
    - Tuyệt đối không gán chuỗi Token tĩnh (Hard-coded Token).
    - Trích xuất JWT linh hoạt sau bước Login: `const token = res.json('token');`
    - Tự động gắn token vào tiêu đề ủy quyền của mọi request phía sau: `headers: { 'Authorization': `Bearer ${token}` }`.
  - **2. Tối ưu hóa Bộ nhớ với SharedArray trong Data-Driven Testing**:
    - Thách thức: Khi chạy 500 VUs, nếu nạp CSV thông thường sẽ nhân bản 500 mảng dữ liệu vào RAM, gây nguy cơ tràn bộ nhớ máy phát tải.
    - Giải pháp k6: Sử dụng `new SharedArray('users', () => papaparse.parse(...))` giúp nạp tệp 601 tài khoản vào RAM **duy nhất một lần** ở chế độ Read-Only, toàn bộ 500 VUs cùng chia sẻ chung vùng nhớ.
  - **3. Cơ chế Deep Assertions chống "Thành công Giả mạo" (Silent HTTP 200)**:
    - Không kiểm tra nông `r.status === 200`. Kiểm tra sâu logic nghiệp vụ:
    - *Login*: Bắt buộc `res.json('token').length > 0`.
    - *Apply Coupon*: Bắt buộc `res.json('discount') > 0`.
    - *Checkout*: Bắt buộc `res.json('orderId') !== undefined`.

---

## PHẦN 6: ỨNG DỤNG AI TRONG QUY TRÌNH KIỂM THỬ (AI-AUGMENTED TESTING)

---

### Slide 19: Quy trình Sinh Kịch bản Tự động bằng AI (Prompt Engineering)
* **Visual & Layout Suggestion**: Sơ đồ quy trình 3 khối (Input: HAR File + API Docs $\rightarrow$ Large Language Model: Claude 3.5 Sonnet / ChatGPT $\rightarrow$ Output: Raw k6 Script `ai_generated_raw.js`). Kèm khung trích dẫn Prompt có cấu trúc chuẩn.
* **Slide Title**: QUY TRÌNH TỰ ĐỘNG HÓA SINH SCRIPT KIỂM THỬ BẰNG TRÍ TUỆ NHÂN TẠO
* **Slide Content**:
  - **Bối cảnh ứng dụng**: Việc viết kịch bản kiểm thử tải thủ công đòi hỏi nhiều giờ định nghĩa cấu trúc gói tin, header và kiểm tra mã lỗi. Nhóm ứng dụng LLM để tự động hóa khâu tạo khung mã nguồn.
  - **Phương pháp Prompting có Ngữ cảnh & Ràng buộc Kỹ thuật (Context-Aware Prompt)**:
    - *Role Definition*: "Bạn là một Chuyên gia Kiểm thử Hiệu năng cao cấp sử dụng Grafana k6."
    - *Context Input*: Cung cấp trích xuất cấu trúc gói tin từ `eshop_session.har` và tài liệu đặc tả OpenAPI của EShop.
    - *Constraint Requirements*: "Tạo kịch bản mô phỏng chu trình mua hàng 7 bước; bổ sung thời gian nghỉ ngẫu nhiên từ 1–3s; phân bổ tỷ lệ hành vi 70% Search, 25% Detail, 5% Checkout; nhúng ngưỡng cam kết SLO $P95 < 500\text{ ms}$."
  - **Kết quả sinh mã tự động**:
    - Mô hình AI xuất ra file kịch bản ban đầu `ai_generated_raw.js` chỉ trong **15 giây** với đầy đủ khung thư viện, hàm điều phối và các lời gọi `http.post()`, `http.get()`.

---

### Slide 20: Kiểm toán & Phản biện Kỹ thuật Mã nguồn do AI sinh ra (AI Code Audit)
* **Slide Title**: PHẢN BIỆN KỸ THUẬT: PHÁT HIỆN 4 LỖI NGẦM CHẾT NGƯỜI CỦA AI (AI AUDIT)
* **Visual & Layout Suggestion**: Bảng phân tích kiểm toán lỗi 4 cột (STT, Lỗi sai phát hiện, Giả định sai lầm của AI, Hậu quả thực tế khi chạy tải). Nền trắng, làm nổi bật các dòng chữ cảnh báo đỏ/đen đậm.
* **Slide Content**:

| STT | Lỗi sai phát hiện | Bản chất giả định sai lầm của AI (Silent Assumption) | Hậu quả thực tế khi thực thi |
| :---: | :--- | :--- | :--- |
| **1** | **Sai quy chuẩn Payload** | AI giả định API `/api/checkout` dùng chuẩn `camelCase` (`userId`, `shippingAddress`, `cartItems`). Backend EShop quy định nghiêm ngặt `snake_case` (`user_id`, `shipping_address`, `items`). | Backend không parse được dữ liệu, **100% request thanh toán bị lỗi 400 Bad Request**. |
| **2** | **Thiếu trường dữ liệu bắt buộc** | Khi gọi `/api/apply-coupon`, AI chỉ truyền `{ code: 'SAVE10' }`. Thực tế backend cần thêm trường `total_amount` để thẩm định giá trị đơn hàng tối thiểu. | Toàn bộ request áp coupon thất bại (HTTP 400), làm đứt gãy toàn bộ chuỗi giao dịch phía sau. |
| **3** | **Quên Tương quan Động** | AI gán một chuỗi Token tĩnh (`Bearer eyJhbGci...`) hoặc bỏ quên việc bóc tách JWT từ bước Login để truyền vào Header của các API phía sau. | Mọi API yêu cầu xác thực (`/api/cart`, `/api/checkout`) bị máy chủ chặn đứng với lỗi **HTTP 401 Unauthorized**. |
| **4** | **Bỏ quên Data-Driven** | AI cấu hình toàn bộ người dùng ảo (VUs) dùng chung duy nhất một tài khoản tĩnh (`user@example.com`). | Vi phạm ràng buộc `max_uses_per_user = 1`. Chỉ 1 VU đầu tiên mua thành công, **499 VUs còn lại bị từ chối coupon**. |

---

### Slide 21: Tinh chỉnh Kịch bản Chuẩn & Khả năng Tái sử dụng của AI Workflow
* **Slide Title**: HOÀN THIỆN KỊCH BẢN TINH CHỈNH & KHẢ NĂNG TỔNG QUÁT HÓA CỦA AI
* **Visual & Layout Suggestion**: So sánh Before / After (Mã lỗi AI sinh ra vs. Mã nguồn đã được nhóm tinh chỉnh `ai_audited_refined.js`). Phía dưới là sơ đồ tái sử dụng AI trong việc phân tích Log và xuất báo cáo tự động.
* **Slide Content**:
  - **Hoàn thiện Kịch bản Kiểm toán Chuẩn (`ai_audited_refined.js`)**:
    - Nhóm bổ sung module `SharedArray` nạp 601 tài khoản; chuẩn hóa Payload sang `snake_case`; tích hợp `total_amount = 1500000`; nhúng Deep Assertions và biến môi trường linh hoạt.
    - Kịch bản chạy mượt mà, tỷ lệ lỗi giảm từ $100\%$ về đúng $0.00\%$.
  - **Ứng dụng AI vào Tầng Phân tích Báo cáo & Nhận diện Bất thường**:
    - Nạp toàn bộ kết quả đo JSON của k6 và log máy chủ vào AI với Prompt: "Phân tích mối tương quan giữa sự gia tăng VUs và hiện tượng đuôi trễ P99 tại endpoint Checkout."
    - AI nhận diện chính xác: Hiện tượng suy giảm thông lượng tại mốc 500 VUs bắt nguồn từ việc SQLite phải xếp hàng khóa tệp (Write Lock Serialization), không phải do nghẽn CPU Node.js.
  - **Tính tổng quát hóa & Tái sử dụng (Reusability Framework)**:
    - Quy trình Prompting + AI Audit của nhóm có thể áp dụng ngay cho bất kỳ dự án API nào khác tại FIT@HCMUS chỉ cần thay đổi tệp đặc tả OpenAPI/HAR đầu vào.

---

## PHẦN 7: KẾT QUẢ ĐO LƯỜNG & PHÂN TÍCH CHUYÊN SÂU TỪ TEST REPORT

---

### Slide 22: Thiết kế Mô hình Tải Đa cấp độ Thực nghiệm trên EShop
* **Visual & Layout Suggestion**: Biểu đồ phân bổ tải theo thời gian (Workload Profiles) thể hiện 3 đường cong tải trên cùng một hệ trục tọa độ: Đường Baseline (phẳng ở 50 VUs), Đường Spike (nhảy vọt dốc đứng lên 500 VUs), Đường Endurance (kéo dài 30 phút).
* **Slide Title**: THIẾT KẾ CÁC KỊCH BẢN THỬ THÁCH NĂNG LỰC HỆ THỐNG ESHOP
* **Slide Content**:
  - **Cấp độ 1: Smoke Test (`smoke_test.js`)**:
    - Quy mô: 1 VU chạy trong 1 phút | Mục tiêu: Sanity check 7 API và kiểm tra môi trường.
  - **Cấp độ 2: Baseline Load Test (`baseline_load.js`)**:
    - Quy mô: 50 VUs duy trì liên tục trong 5 phút (30s tăng tải $\rightarrow$ 4m duy trì $\rightarrow$ 30s hạ tải).
    - Tỷ lệ hành vi chuẩn: 70% Tìm kiếm, 25% Chi tiết, 5% Đặt hàng | Think Time: 1–3s ngẫu nhiên.
    - Mục tiêu: Nghiệm thu 5 tiêu chí cam kết chất lượng dịch vụ (SLO Verification).
  - **Cấp độ 3: Spike & Stress Test (`spike_test.js`)**:
    - Quy mô: Tăng vọt từ $50 \rightarrow 500\text{ VUs}$ trong $30\text{ giây}$ (gấp 10 lần tải thông thường).
    - Duy trì đỉnh tải 500 VUs trong 2 phút; hạ tải về 0 trong 90 giây để khảo sát phục hồi.
    - Mục tiêu: Thử thách sức chịu đựng của SQLite Single-writer Lock và kiểm tra độ đàn hồi (Resilience).
  - **Cấp độ 4: Endurance Test (`endurance_test.js`)**:
    - Quy mô: 50 VUs chạy liên tục suốt 30 phút (90% Đọc danh mục, 10% Xem chi tiết).
    - Mục tiêu: Giám sát rò rỉ bộ nhớ (Memory Leak) và độ phình dữ liệu lưu trữ.

---

### Slide 23: Kết quả Thực nghiệm Tổng hợp trên k6 & Đối chiếu SLO
* **Slide Title**: BÁO CÁO SỐ LIỆU ĐO LƯỜNG GRAFANA k6 & NGHIỆM THU CHỈ TIÊU SLO
* **Visual & Layout Suggestion**: Bảng số liệu tổng hợp kết quả 4 kịch bản (Kịch bản, Quy mô, Tổng Requests, Throughput, P50, P95, P99, Error %, CPU, RAM, Đánh giá). Các dòng PASS được làm nổi bật với chữ in đậm tương phản cao.
* **Slide Content**:

| Kịch bản kiểm thử | Quy mô & Thời gian | Tổng Requests | Thông lượng (RPS) | P50 (ms) | P95 (ms) | P99 (ms) | Tỷ lệ lỗi (%) | CPU Backend | RAM Backend | Đánh giá SLO |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Smoke Test** | 1 VU (1 phút) | 8 reqs | ~0.15 req/s | 1.8 ms | 10.0 ms | 10.5 ms | 0.00% | < 5% | ~68 MB | **PASS** (100% Checks) |
| **2. Baseline Load** | 50 VUs (5 phút) | 7,570 reqs | 25.16 req/s | 1.6 ms | 3.95 ms | 8.12 ms | 0.00% | 12% – 16% | 87.4 MB | **PASS** (Đạt chuẩn 5/5) |
| **3. Spike & Stress** | 50 $\rightarrow$ 500 VUs (5 phút) | 59,621 reqs | 197.86 req/s | 1.7 ms | 4.12 ms | 18.40 ms | 0.00% | 22% – 28% | 130.5 MB | **PASS** (Tự phục hồi 100%) |
| **4. Endurance Test** | 50 VUs (30 phút) | 54,210 reqs | 30.12 req/s | 1.5 ms | 3.80 ms | 7.50 ms | 0.00% | 10% – 14% | 92.0 MB | **PASS** (Không leak RAM) |

* **Kết luận Đối chiếu SLO (Mục tiêu: $P95 < 500\text{ ms}$, $\text{Error} < 1\%$, $\text{Throughput} \ge 20\text{ req/s}$, $\text{CPU} < 80\%$, $\text{RAM} < 300\text{ MB}$)**:
  - Hệ thống EShop trên nền tảng k6 **ĐẠT CHUẨN TUYỆT ĐỐI 100% (5/5 tiêu chí PASS)**.
  - $P95$ thực tế ($3.95\text{ ms}$) chỉ bằng $\approx 0.8\%$ mức trần cam kết nhờ kiến trúc Non-blocking I/O của Node.js.

---

### Slide 24: Phân rã Độ trễ theo Endpoint & Nhận diện Điểm nóng Hiệu năng
* **Slide Title**: PHÂN RÃ HIỆU NĂNG THEO TỪNG ENDPOINT (ENDPOINT LATENCY BREAKDOWN)
* **Visual & Layout Suggestion**: Bảng phân rã độ trễ 7 API kèm biểu đồ cột ngang so sánh giá trị P95 giữa Nhóm Đọc (Read APIs) và Nhóm Ghi (Write APIs). Làm nổi bật sự chênh lệch vượt bậc của `/api/checkout`.
* **Slide Content**:

| Tên Endpoint API | Phương thức | Vai trò nghiệp vụ | Tỷ lệ tải (% Mix) | P50 (ms) | P95 (ms) | P99 (ms) | Max (ms) | Đánh giá |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `POST /api/login` | POST | Xác thực & cấp JWT Token | 0.7% | 1.9 ms | 3.2 ms | 17.8 ms | 18.2 ms | CPU-bound (Bcrypt hashing) |
| `GET /api/products` | GET | Tìm kiếm & Duyệt danh mục | 60.0% | 1.5 ms | 2.0 ms | 3.3 ms | 11.2 ms | Rất nhanh (SQLite Shared Lock) |
| `GET /api/products/:id` | GET | Xem chi tiết sản phẩm | 21.8% | 1.4 ms | 2.0 ms | 4.5 ms | 9.4 ms | Rất nhanh (Tối ưu Cache OS) |
| `POST /api/cart` | POST | Thêm mặt hàng vào giỏ | 4.4% | 1.4 ms | 2.0 ms | 2.5 ms | 6.8 ms | Xử lý logic RAM Node.js |
| `POST /api/apply-coupon` | POST | Thẩm định mã giảm giá | 4.4% | 1.9 ms | 2.9 ms | 5.0 ms | 8.1 ms | Kiểm tra điều kiện đơn hàng |
| `POST /api/checkout` | POST | **Ghi đơn hàng vào Database** | 4.4% | **5.0 ms** | **13.6 ms** | **23.4 ms** | **30.5 ms** | **Nút thắt độ trễ cao nhất** |
| `GET /api/orders/my-orders` | GET | Tra cứu lịch sử mua hàng | 4.4% | 1.6 ms | 2.7 ms | 4.1 ms | 7.9 ms | Đọc dữ liệu cá nhân theo User |

* **Phát hiện Kỹ thuật mang tính cốt lõi**:
  - Nhóm API Đọc chiếm $81.8\%$ lưu lượng có độ trễ cực thấp ($P95 \le 2.0\text{ ms}$).
  - **Điểm nóng duy nhất**: `POST /api/checkout` có $P95$ cao gấp **6.8 lần** và $P99$ cao gấp **7 lần** các API khác do hàng đợi khóa ghi tệp SQLite tuần tự (Single-writer Lock).

---

### Slide 25: Phân tích Diễn biến 4 Pha trong Bài Kiểm thử Đột biến (Spike Test)
* **Slide Title**: PHÂN TÍCH 4 GIAI ĐOẠN SỐC TẢI FLASH SALE VÀ KHẢ NĂNG TỰ PHỤC HỒI
* **Visual & Layout Suggestion**: Biểu đồ diễn biến thời gian thực của Spike Test (Hình 5.1 trong Report). Trục hoành là thời gian (0 đến 5 phút), trục tung bên trái là số VUs (50 lên 500), trục tung bên phải là Throughput (vọt lên ~200 req/s) và Latency.
* **Slide Content**:
  - **Pha 1 (Warm-up / Làm ấm: 0:00 – 1:00 | 50 VUs)**:
    - Vận hành ổn định ở tải nền để JIT compiler tối ưu hóa mã máy và thiết lập bộ đệm I/O tới SQLite, triệt tiêu hiện tượng khởi động nguội (Cold Start).
  - **Pha 2 (Spike Ramp-up / Bùng nổ tải: 1:00 – 1:30 | 50 $\rightarrow$ 500 VUs)**:
    - Lưu lượng tăng vọt gấp 10 lần trong 30 giây (+15 VUs/giây). Nhờ kiến trúc bất đồng bộ hướng sự kiện, Node.js tiếp nhận trơn tru hàng nghìn socket TCP mà không tràn hàng đợi mạng, tỷ lệ rớt gói $0\%$.
  - **Pha 3 (Peak Stress / Đỉnh áp lực: 1:30 – 3:30 | 500 VUs)**:
    - Duy trì áp lực tối đa trong 2 phút; thông lượng đỉnh chạm **197.86 req/s**, xử lý dồn dập hơn 2,500 đơn hàng.
    - Bộ nhớ RAM tiến trình Node.js phình từ $87\text{ MB}$ lên đỉnh $130.5\text{ MB}$ để lưu trữ bộ đệm kết nối tạm thời. Không xảy ra lỗi khóa chết dữ liệu `SQLITE_BUSY`.
  - **Pha 4 (Recovery / Tự phục hồi: 3:30 – 5:00 | 500 $\rightarrow$ 0 VU)**:
    - Hạ tải nhanh về 0 trong 90 giây. Độ trễ lập tức hạ về mức $< 2.0\text{ ms}$ mà không bị tồn đọng hàng đợi (No backlog). Bộ gom rác V8 thu hồi RAM về mức an toàn ($90\text{ MB}$).
    - **Kết luận**: Hệ thống EShop đạt độ đàn hồi và khả năng tự phục hồi hoàn hảo (**100% Resilience**).

---

### Slide 26: Đối chiếu Chéo Kết quả Thực nghiệm: k6 vs. JMeter vs. Locust
* **Slide Title**: ĐỐI CHIẾU THỰC NGHIỆM ĐA CÔNG CỤ TRÊN CÙNG HỆ THỐNG ESHOP
* **Visual & Layout Suggestion**: Bảng so sánh 3 cột kết quả giữa k6, JMeter và Locust trên 2 kịch bản (Baseline 50 VUs và Spike 500 VUs). Nền trắng, làm nổi bật sự khác biệt sâu sắc giữa mô hình vòng lặp mở có Think Time và vòng lặp đóng.
* **Slide Content**:

| Chỉ số thực nghiệm | Grafana k6 (JavaScript) | Apache JMeter (Java XML) | Locust (Python) |
| :--- | :--- | :--- | :--- |
| **Baseline: Tổng Requests** | 7,570 requests | **46,038 requests** (gấp 6 lần) | 7,593 requests |
| **Baseline: Thông lượng (RPS)** | 25.16 req/s (Think Time 1-3s) | 153.84 req/s (Bắn tải dồn dập) | 25.25 req/s (Think Time 1-3s) |
| **Baseline: Độ trễ P95** | 3.95 ms | 4.00 ms | 7.00 ms |
| **Baseline: Tỷ lệ lỗi (%)** | **0.00%** (PASS) | **12.85%** (FAIL SLO) | **0.00%** (PASS) |
| **Baseline: RAM Máy phát tải** | ~15 MB RAM | ~350 MB RAM | ~45 MB RAM |
| **Spike: Thông lượng Đỉnh** | 197.86 req/s | > 1,100 req/s | 139.68 req/s |
| **Spike: Độ trễ P95 / P99** | P95: 4.12 ms \| P99: 18.40 ms | P95: 215.0 ms \| P99: 497.0 ms | P95: 10.0 ms \| P99: 30.0 ms |
| **Spike: Tỷ lệ lỗi (%)** | **0.00%** (An toàn có kiểm soát) | **77.96%** (Bão hòa kết nối mạng) | **0.00%** (Ổn định) |

* **Phân tích Nguyên nhân Kỹ thuật**:
  - k6 và Locust phản ánh chính xác nhịp điệu người dùng thật nhờ Think Time ($1\text{–}3\text{s}$) nên có số request và thông lượng gần như tương đương tuyệt đối ($\approx 25\text{ req/s}$).
  - JMeter chạy theo vòng lặp đóng dồn dập (Closed Loop) làm bùng nổ thông lượng, dẫn đến cạn kiệt dải cổng tạm thời (`TIME_WAIT`) trên máy phát tải và kích hoạt lỗi khóa chết SQLite `SQLITE_BUSY` ở bài Spike.

---

## PHẦN 8: PHÂN TÍCH BOTTLENECK, ĐIỂM YẾU CÔNG CỤ & BÀI HỌC THỰC TIỄN

---

### Slide 27: Phân loại Nút thắt (Bottleneck Taxonomy) & Phân tích Điểm nóng EShop
* **Slide Title**: PHÂN LOẠI NÚT THẮT HIỆU NĂNG & NGUYÊN NHÂN CỐT LÕI TRÊN ESHOP
* **Visual & Layout Suggestion**: Sơ đồ cây phân loại 4 tầng nút thắt (Application, Database, Network/Infra, Load Generator). Bên cạnh là hộp chi tiết mổ xẻ nguyên nhân kỹ thuật của lỗi SQLite trên EShop.
* **Slide Content**:
  - **Hệ thống hóa 4 Tầng Điểm nghẽn Hiệu năng (Bottleneck Taxonomy)**:
    - *Tầng Ứng dụng*: Thuật toán kém tối ưu, băm mật khẩu Bcrypt ngốn CPU, rò rỉ bộ nhớ Heap.
    - *Tầng Cơ sở Dữ liệu*: Truy vấn chậm (thiếu Index), lỗi $N+1$, tranh chấp khóa ghi (Lock Contention).
    - *Tầng Mạng & Hạ tầng*: Nghẽn băng thông, cạn kiệt File Descriptors, bão hòa Socket `TIME_WAIT`.
    - *Tầng Máy phát tải*: Nghẽn CPU do Context Switching, hiện tượng bỏ sót hàng đợi (Coordinated Omission).
  - **Điểm nóng số 1 trên EShop: Tranh chấp Khóa ghi SQLite (Single-writer Lock)**:
    - SQLite là File-based DB. Thao tác Đọc dùng Shared Lock (chạy song song), nhưng thao tác Ghi (INSERT đơn hàng) đòi hỏi Khóa độc quyền (Exclusive Lock).
    - Hàng trăm VUs checkout đồng thời buộc driver Node.js phải xếp hàng tuần tự hóa các lệnh ghi (Write Serialization Queue). Khi hàng đợi quá dài vượt ngưỡng timeout, hệ thống trả về lỗi `SQLITE_BUSY: database is locked`.
  - **Điểm nóng số 2: Nghẽn CPU tức thời tại API Login**:
    - Hàm băm Bcrypt và ký số JWT là tác vụ CPU-bound. Việc dồn tải đăng nhập chiếm dụng luồng chính Event Loop của Node.js, đẩy đuôi trễ $P99$ của Login lên $17.8\text{ ms}$.

---

### Slide 28: Đánh giá Hạn chế & Chế độ Thất bại của Công cụ (Tool Failure Modes)
* **Slide Title**: ĐIỂM YẾU VÀ CÁC CHẾ ĐỘ THẤT BẠI GÂY SAI LỆCH SỐ LIỆU ĐO KIỂM
* **Visual & Layout Suggestion**: Bố cục 3 khối cảnh báo kỹ thuật (Failure Mode 1, 2, 3). Nền trắng, viền hộp đen đậm, sử dụng biểu tượng cảnh báo tam giác tối giản.
* **Slide Content**:
  - **1. Bẫy Thành công Giả mạo (Silent HTTP 200 / False Positives)**:
    - *Nguyên nhân*: Server gặp lỗi nghiệp vụ (hết hàng, lỗi DB lock) nhưng lập trình viên bắt try-catch ẩu, vẫn trả về HTTP 200 kèm body `{"success": false, "error": "Database locked"}`.
    - *Hậu quả*: Công cụ báo Pass 100% (Error Rate 0%) dù thực tế không có đơn hàng nào được tạo!
    - *Giải pháp*: Bắt buộc dùng **Deep Assertions** kiểm tra tính hợp lệ của trường `orderId` trong JSON.
  - **2. Cạn kiệt Cổng Mạng Tạm thời trên Máy phát tải (Ephemeral Port Exhaustion)**:
    - *Nguyên nhân*: Chạy công cụ phát tải (JMeter/k6) và Backend trên cùng một máy với thông lượng cao. Hàng nghìn kết nối TCP đóng lại nhưng bị giữ ở trạng thái `TIME_WAIT` (120s).
    - *Hậu quả*: Hết cổng mở socket mới, hệ điều hành trả lỗi `Connection Refused` do lỗi từ máy test, không phải do server!
  - **3. Coordinated Omission trong Mô hình Tải Đóng (Closed Loop Model)**:
    - *Bản chất*: Khi server bị chậm, các VUs bị kẹt chờ phản hồi cũ mà không gửi tiếp request mới theo đúng lịch trình, vô tình làm giảm áp lực tải thực tế, khiến chỉ số phân vị $P95, P99$ đo được thấp hơn thực tế người dùng phải chịu đựng.

---

### Slide 29: Case Study Thực tế: Sự cố Sập Cụm Cơ sở Dữ liệu MySQL tại GitHub
* **Slide Title**: BÀI HỌC THỰC TIỄN TỪ SỰ CỐ GIÁN ĐOẠN DỊCH VỤ CỦA GITHUB (THÁNG 02/2020)
* **Visual & Layout Suggestion**: Sơ đồ phân tích chuỗi phản ứng dây chuyền (Cascading Failure Timeline) của sự cố GitHub. Bên dưới là bảng đối chiếu tương đồng trực tiếp giữa Sự cố GitHub và Thực nghiệm EShop.
* **Slide Content**:
  - **Bối cảnh Sự cố (GitHub Post-Incident Analysis - 02/2020)**:
    - Cụm cơ sở dữ liệu trung tâm `mysql1` của GitHub bị suy giảm hiệu năng nghiêm trọng trong **4 đợt liên tiếp**, tổng thời gian gián đoạn lên tới **8 giờ 14 phút**.
  - **Chuỗi Phản ứng Dây chuyền Gây Sập Hệ thống (Cascading Failure)**:
    - *Đột biến tải*: Một số tác vụ bảo trì ngầm và tính năng mới gửi dồn dập các truy vấn nặng về I/O tới máy chủ chính (Primary DB).
    - *Nghẽn tầng trung gian ProxySQL*: Các kết nối từ Application Server tới ProxySQL bị giữ mở quá lâu, làm cạn kiệt toàn bộ hồ kết nối và vượt ngưỡng giới hạn `File Descriptors`.
    - *Hiệu ứng tuyết lở (Avalanche Effect)*: Người dùng thấy trang quay chậm liền liên tục nhấn F5 (Refresh), tạo ra lượng tải nhân tạo tăng vọt, đẩy cụm `mysql1` vào trạng thái tê liệt hoàn toàn.
  - **Đối chiếu Tương đồng giữa EShop và GitHub**:
    - Cả hai đều đối mặt với nút thắt nghẽn tranh chấp tại tầng cơ sở dữ liệu quan hệ dưới áp lực tải đột biến.
    - Cả hai đều chứng minh: **Tài nguyên I/O đĩa cứng và Connection Pool là giới hạn vật lý đầu tiên bị gãy đổ**, trước cả năng lực tính toán của CPU ứng dụng.

---

### Slide 30: Đề xuất Giải pháp Cải tiến Kiến trúc Hệ thống SUT
* **Slide Title**: ĐỀ XUẤT CẢI TIẾN KIẾN TRÚC CHO HỆ THỐNG THƯƠNG MẠI ĐIỆN TỬ
* **Visual & Layout Suggestion**: Sơ đồ kiến trúc cải tiến mục tiêu (Target Architecture). Thể hiện rõ khối `Redis Caching`, `Message Queue (RabbitMQ)` và cụm cơ sở dữ liệu `PostgreSQL Read/Write Replicas`.
* **Slide Content**:
  - **1. Tách biệt Luồng Đọc/Ghi & Bộ nhớ đệm (Read/Write Splitting & Caching Layer)**:
    - *Vấn đề*: Trong EShop, thao tác Đọc chiếm tới $81.8\%$ tải và cùng cạnh tranh tài nguyên tệp với thao tác Ghi.
    - *Giải pháp*: Áp dụng Cache-Aside Pattern với **Redis** để đệm danh mục và chi tiết sản phẩm. Giải phóng $80\% - 90\%$ áp lực I/O khỏi cơ sở dữ liệu chính.
  - **2. Bất đồng bộ hóa Giao dịch qua Hàng đợi Tin nhắn (Message Queue)**:
    - *Vấn đề*: API Checkout hiện xử lý đồng bộ (Synchronous), người dùng gửi request $\rightarrow$ khóa DB $\rightarrow$ ghi đơn $\rightarrow$ trả về, gây nghẽn khóa tức thì khi có Flash Sale.
    - *Giải pháp*: Đưa **RabbitMQ** hoặc **Kafka** vào giữa. Khi khách bấm thanh toán, API trả về ngay **HTTP 202 Accepted** (kèm mã theo dõi). Các Worker ngầm sẽ rút đơn hàng từ hàng đợi và ghi tuần tự vào DB theo tốc độ máy chủ chịu đựng được.
  - **3. Di chuyển Cơ sở Dữ liệu sang RDBMS có MVCC (PostgreSQL / MySQL)**:
    - Thay thế SQLite bằng PostgreSQL hỗ trợ Multi-Version Concurrency Control (cho phép nhiều luồng cùng ghi trên các dòng khác nhau) kết hợp Connection Pooler chuyên dụng (**PgBouncer**).
  - **4. Nguyên tắc Kiểm thử Chuẩn mực**: Luôn tách rời máy phát tải khỏi máy chủ SUT khi kiểm thử ở quy mô $> 200\text{ VUs}$.

---

## PHẦN 9: BÀI TẬP ÁP DỤNG (HANDS-ON LAB) & TỔNG KẾT

---

### Slide 31: Bài tập Thực hành cho Lớp (Hands-on Exercise & Hints)
* **Slide Title**: BÀI TẬP ÁP DỤNG THỰC HÀNH TẠI LỚP (HANDS-ON LAB WORKSHEET)
* **Visual & Layout Suggestion**: Bố cục dạng đề bài Lab chuẩn mực FIT@HCMUS. Chia 2 phần rõ rệt: Đề bài yêu cầu (Requirements) và Gợi ý kỹ thuật từng bước (Step-by-step Hints).
* **Slide Content**:
  - **Đề bài Thực hành**:
    - "Sinh viên hãy cài đặt công cụ Grafana k6 và thực hiện kiểm thử hiệu năng cho API Giỏ hàng (`POST /api/cart`) của hệ thống EShop theo kịch bản: Tăng tải từ 0 lên **30 VUs trong 1 phút**, giữ tải **3 phút**, đo lường P95 và thẩm định tiêu chí SLO."
  - **Yêu cầu Kỹ thuật bắt buộc**:
    - 1. Bóc tách động JWT Token từ API Login đưa vào Header Authorization.
    - 2. Đọc mã sản phẩm (`productId`) ngẫu nhiên từ danh sách dữ liệu.
    - 3. Thiết lập Thresholds: Phán quyết FAILED nếu $P95 > 300\text{ ms}$ hoặc Tỷ lệ lỗi $> 2\%$.
  - **Gợi ý Thực hiện (Step-by-step Hints)**:
    - *Gợi ý 1*: Sử dụng template kịch bản mẫu tại thư mục `k6-eshop/exercise_template.js`.
    - *Gợi ý 2*: Dùng cú pháp `check(res, { 'Cart updated': (r) => r.status === 200 && r.json('items').length > 0 })`.
    - *Gợi ý 3*: Chạy lệnh dòng lệnh và kiểm tra exit code: `k6 run exercise_template.js; echo $?`.

---

### Slide 32: Đóng góp Cá nhân, Tự đánh giá & Minh bạch Sử dụng AI (AI Disclosure)
* **Slide Title**: MINH BẠCH SỬ DỤNG AI & ĐÓNG GÓP THÀNH VIÊN (AI AUDIT DISCLOSURE)
* **Visual & Layout Suggestion**: Bảng công bố sử dụng AI theo biểu mẫu chuẩn của FIT@HCMUS (Công cụ AI, Mục đích sử dụng, Khâu kiểm chứng của con người, Trách nhiệm học thuật). Phía dưới là chữ ký xác nhận số của 3 thành viên.
* **Slide Content**:
  - **Minh bạch Sử dụng AI (AI Disclosure Statement)**:
    - *Công cụ sử dụng*: ChatGPT (GPT-4o) và Claude 3.5 Sonnet.
    - *Mục đích*: Hỗ trợ sinh khung kịch bản k6 từ tệp HAR, gợi ý cấu trúc bảng ma trận khảo sát và rà soát lỗi chính tả văn bản.
    - *Khâu kiểm soát của con người*: Nhóm đã tự tay thực hiện quy trình **Code Audit**, phát hiện và hiệu chỉnh 4 lỗi sai thực tế nghiêm trọng của AI; 100% số liệu đo lường trong báo cáo là dữ liệu thực nghiệm thực tế từ các lần chạy tải trên máy trạm.
  - **Đóng góp của các thành viên (Hoàn thành 100%)**:
    - Trương Thành Phát (33.3%): Kỹ thuật k6, Prompt Engineering, AI Audit, Phân tích số liệu.
    - Thái Thiên Phú (33.3%): Kỹ thuật JMeter, Thiết kế kịch bản XML, Khảo sát công cụ.
    - Lục Hoàng Tuấn (33.3%): Kỹ thuật Locust, Video Demo Screencast, Soạn bài tập Lab.

---

### Slide 33: Tổng kết & Phiên Hỏi - Đáp (Conclusion & Q&A)
* **Slide Title**: TỔNG KẾT BÀI HỌC KINH NGHIỆM & PHIÊN HỎI - ĐÁP (Q&A)
* **Visual & Layout Suggestion**: Layout trang kết tối giản, thanh lịch. Nền trắng chữ đen, dòng chữ "THANK YOU FOR LISTENING" to rõ ở trung tâm. Bên dưới là các kênh tiếp nhận câu hỏi, link Slide, mã nguồn GitHub và mã QR tải tài liệu.
* **Slide Content**:
  - **3 Thông điệp Cốt lõi Đọng lại (Key Takeaways)**:
    - 1. Performance Testing là bài toán đo lường khoa học: Luôn dựa vào phân vị ($P95/P99$) và mô hình tải thực tế, không tin vào giá trị Average.
    - 2. Lựa chọn công cụ phù hợp với bối cảnh: **Grafana k6** cho đường ống CI/CD hiện đại & AI; **Apache JMeter** cho hệ thống đa giao thức doanh nghiệp.
    - 3. Cảnh giác với AI: Luôn kiểm toán mã nguồn (Code Audit) trước khi chạy tải để tránh các lỗi giả định tai hại.
  - **Tài nguyên Seminar đính kèm**:
    - GitHub Repo: [https://github.com/tthphat/Performance-Testing-Seminar-Gr07](https://github.com/tthphat/Performance-Testing-Seminar-Gr07)
    - Báo cáo Kỹ thuật (51 trang Markdown) & Video Demo Playlist 1080p trên YouTube.
  - **Sẵn sàng tiếp nhận câu hỏi phản biện từ Thầy và các bạn sinh viên!**

---

### Slide 34: Minh bạch & Đóng góp – Demo Testing Tool & Mã nguồn
* **Slide Title**: DEMO TESTING TOOL & GITHUB
* **Visual & Layout Suggestion**: Layout trang kết chuyên nghiệp, minh bạch. Phần trên thể hiện nổi bật liên kết kho lưu trữ GitHub chính thức. Phần dưới là bảng tổng hợp video Demo Testing Tool trực tiếp của 3 thành viên tương ứng với 3 công cụ (k6, JMeter, Locust), định dạng liên kết YouTube trực quan.
* **Slide Content**:
  - **Github**:
    - [https://github.com/tthphat/Performance-Testing-Seminar-Gr07](https://github.com/tthphat/Performance-Testing-Seminar-Gr07)
  - **Demo Testing Tool**:

| Thành viên | Công cụ | Demo Link |
| :--- | :---: | :--- |
| **Trương Thành Phát** | k6 | [https://youtu.be/gHTq7LjLJao](https://youtu.be/gHTq7LjLJao) |
| **Thái Thiên Phú** | JMeter | [https://youtu.be/-DFjuYtZvGs](https://youtu.be/-DFjuYtZvGs) |
| **Lục Hoàng Tuấn** | Locust | [https://youtu.be/K2VuPEQWroA](https://youtu.be/K2VuPEQWroA) |

---

## BỘ CÂU HỎI & HƯỚNG DẪN TRẢ LỜI PHẢN BIỆN DÀNH CHO NHÓM (DEFENSE CHEAT-SHEET)

Để giúp nhóm đạt điểm tối đa (9.5 – 10.0) khi bảo vệ trước Hội đồng phản biện của Thầy Lộc và Thầy Vũ, dưới đây là 4 câu hỏi hóc búa nhất thường gặp cùng gợi ý câu trả lời chuẩn xác:

### 1. Câu hỏi của Giảng viên: "Tại sao trong bài Spike Test, JMeter bị lỗi tới 77.96% trong khi k6 lại đạt tỷ lệ lỗi 0.00% trên cùng một mức tải 500 VUs?"
* **Gợi ý trả lời**:
  > "Thưa Thầy, nguyên nhân không phải do k6 xử lý tốt hơn máy chủ, mà do **mô hình phát tải khác nhau**. Ở k6, nhóm cấu hình có Think Time ngẫu nhiên (1-3s) và mô hình Ramping VUs có kiểm soát, nên thông lượng đỉnh chỉ đạt ~198 req/s – nằm trong ngưỡng SQLite có thể xếp hàng ghi tuần tự. Ngược lại, ở JMeter, kịch bản chạy vòng lặp đóng dồn dập không có Think Time, đẩy thông lượng lên tới hơn 1,100 req/s. Mức tải này làm bão hòa hoàn toàn hàng đợi I/O của SQLite, kích hoạt lỗi `SQLITE_BUSY: database is locked`, đồng thời làm cạn kiệt dải cổng mạng tạm thời (Ephemeral Ports) trên máy trạm. Do đó, JMeter đã đóng vai trò của một bài Stress Test phá hủy, chỉ ra giới hạn gãy đổ của hệ thống."

### 2. Câu hỏi của Giảng viên: "Làm thế nào nhóm phát hiện được lỗi Coordinated Omission và đã khắc phục như thế nào trên k6?"
* **Gợi ý trả lời**:
  > "Thưa Thầy, Coordinated Omission xảy ra khi kịch bản chạy theo mô hình vòng lặp đóng (Closed-loop Model `ramping-vus`). Khi backend bị chậm, các VUs phải chờ request cũ xong mới gửi tiếp request mới, vô tình che giấu thời gian người dùng thật phải chờ đợi trong hàng đợi. Nhóm phát hiện ra điều này khi đối chiếu số lượng request thực tế đạt được thấp hơn lưu lượng kỳ vọng dù số VUs không đổi. Để khắc phục, nhóm đã chuyển sang sử dụng bộ điều phối mô hình mở **Arrival-rate Executor** (`constant-arrival-rate` trong k6). Khi đó, k6 sẽ bắn request theo tốc độ cố định bất kể máy chủ phản hồi nhanh hay chậm, giúp đo đạc chính xác 100% độ trễ hàng đợi thực tế."

### 3. Câu hỏi của Giảng viên: "Tại sao nhóm phải dùng SharedArray của k6 thay vì đọc file users.csv bằng fs.readFileSync thông thường?"
* **Gợi ý trả lời**:
  > "Thưa Thầy, k6 khởi tạo mỗi Virtual User (VU) bên trong một môi trường JavaScript Runtime (Goja instance) hoàn toàn cô lập để đảm bảo an toàn luồng (Thread-safety). Nếu dùng cơ chế đọc file thông thường, 500 VUs sẽ nhân bản 500 bản sao của mảng 601 users vào bộ nhớ RAM của máy phát tải. Điều này gây lãng phí tài nguyên và có thể làm máy test bị tràn bộ nhớ. Kỹ thuật `SharedArray` của k6 cho phép nạp tệp CSV vào RAM duy nhất một lần dưới dạng bộ nhớ chỉ đọc (Read-only Shared Memory) tại Init Stage, giúp 500 VUs cùng truy xuất chung một mảng dữ liệu mà không tốn thêm một byte RAM nào."

### 4. Câu hỏi của Giảng viên: "Việc AI sinh sai các trường camelCase so với snake_case phản ánh điều gì về rủi ro khi dùng LLM trong Software Testing?"
* **Gợi ý trả lời**:
  > "Thưa Thầy, hiện tượng này phản ánh bản chất của LLM: nó sinh mã dựa trên xác suất thống kê của tập dữ liệu huấn luyện (Training Data Distribution). Trong hệ sinh thái JavaScript/Node.js, chuẩn `camelCase` chiếm đa số, nên AI tự động 'giả định ngầm' (Silent Assumption) rằng payload phải là camelCase dù tài liệu đặc tả backend quy định `snake_case`. Bài học rút ra là: **Tuyệt đối không bao giờ tin tưởng mã nguồn kiểm thử do AI sinh ra nếu chưa qua khâu kiểm toán đối chiếu (Code Audit)**. Kỹ sư QA phải nắm vững đặc tả hệ thống thì mới phát hiện và sửa được các lỗi ngầm tai hại này."
