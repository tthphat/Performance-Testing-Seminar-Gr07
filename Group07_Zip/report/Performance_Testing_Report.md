<div align="center">

### BỘ GIÁO DỤC VÀ ĐÀO TẠO
### TRƯỜNG ĐẠI HỌC KHOA HỌC TỰ NHIÊN – ĐHQG TPHCM
### KHOA CÔNG NGHỆ THÔNG TIN

![TRANG CHỦ][image1]


# BÁO CÁO SEMINAR
## KIỂM THỬ PHẦN MỀM
# PERFORMANCE TESTING

</div>

---

**Giảng viên hướng dẫn:**
- Thầy Trương Phước Lộc
- Thầy Lâm Quang Vũ

**Nhóm sinh viên thực hiện:**
- Trương Thành Phát – 23120319
- Thái Thiên Phú – 23120327
- Lục Hoàng Tuấn – 23120393

---

## LỜI CẢM ƠN

Lời đầu tiên, chúng em xin gửi lời cảm ơn chân thành và sâu sắc nhất đến **Thầy Lâm Quang Vũ**, người đã trực tiếp truyền đạt những kiến thức lý thuyết nền tảng, định hướng chuyên môn và tận tình hướng dẫn chúng em trong suốt quá trình thực hiện bài báo cáo này.

Đồng thời, chúng em xin trân trọng cảm ơn **Thầy Trương Phước Lộc**, người đã trực tiếp hướng dẫn phần thực hành, đưa ra ý kiến, chỉ dẫn tận tâm và hỗ trợ chúng em giải quyết những vấn đề kỹ thuật thực tế trong quá trình triển khai đề tài.

Sự chỉ bảo chu đáo và sự đồng hành của cả hai Thầy là tiền đề vô cùng quan trọng giúp chúng em hoàn thành bài báo cáo một cách trọn vẹn nhất.

Dù đã nỗ lực hoàn thành đề tài bằng tất cả sự nghiêm túc, tuy nhiên do hạn chế về kinh nghiệm chuyên môn, bài làm khó tránh khỏi những sai sót nhất định. Chúng em rất mong nhận được những ý kiến đóng góp quý báu từ quý Thầy để bài báo cáo được hoàn thiện hơn.

Chúng em xin kính chúc **Thầy Lâm Quang Vũ** và **Thầy Trương Phước Lộc** luôn dồi dào sức khỏe, hạnh phúc và gặt hái được nhiều thành công trong sự nghiệp giảng dạy!

Chúng em xin chân thành cảm ơn!

## MỤC LỤC

- [I. Phân Công Công Việc](#i-phân-công-công-việc)
- [II. Khái quát](#ii-khái-quát)
  - [1. Giới thiệu tổng quan](#1-giới-thiệu-tổng-quan)
    - [1.1. Bối cảnh](#1-1-bối-cảnh)
    - [1.2 Lý do chọn đề tài](#1-2-lý-do-chọn-đề-tài)
    - [1.3. Mục tiêu của seminar](#1-3-mục-tiêu-của-seminar)
    - [1.4 Phạm vi nghiên cứu](#1-4-phạm-vi-nghiên-cứu)
  - [2. Các khái niệm cơ bản & Chỉ số đo lường](#2-các-khái-niệm-cơ-bản-&-chỉ-số-đo-lường)
    - [2.1. Khái niệm và bản chất](#2-1-khái-niệm-và-bản-chất)
    - [2.2. Các khái niệm cốt lõi](#2-2-các-khái-niệm-cốt-lõi)
    - [2.3. Các chỉ số đo lường quan trọng](#2-3-các-chỉ-số-đo-lường-quan-trọng)
    - [2.4. Tiêu chí chất lượng dịch vụ](#2-4-tiêu-chí-chất-lượng-dịch-vụ)
    - [2.5. Quy trình kiểm thử hiệu năng](#2-5-quy-trình-kiểm-thử-hiệu-năng)
  - [3. Các loại Performance Testing đã áp dụng](#3-các-loại-performance-testing-đã-áp-dụng)
    - [3.1. Smoke Testing - Kiểm thử tải nhẹ](#3-1-smoke-testing-kiểm-thử-tải-nhẹ)
    - [3.2. Baseline Load Testing - Kiểm thử tải cơ sở](#3-2-baseline-load-testing-kiểm-thử-tải-cơ-sở)
    - [3.3. Spike Testing - Kiểm thử tải đột biến](#3-3-spike-testing-kiểm-thử-tải-đột-biến)
    - [3.4. Endurance Testing / Soak Testing - Kiểm thử độ bền bỉ](#3-4-endurance-testing-/-soak-testing-kiểm-thử-độ-bền-bỉ)
  - [4. Công cụ kiểm thử](#4-công-cụ-kiểm-thử)
    - [4.1. Nhóm tiến hành khảo sát 6 công cụ:](#4-1-nhóm-tiến-hành-khảo-sát-6-công-cụ:)
    - [4.2. Vai trò của các công cụ trong dự án](#4-2-vai-trò-của-các-công-cụ-trong-dự-án)
    - [4.3. Hướng tiếp cận ứng dụng AI (AI-Augmented Testing)](#4-3-hướng-tiếp-cận-ứng-dụng-ai-ai-augmented-testing)
- [III. Hệ thống để kiểm thử](#iii-hệ-thống-để-kiểm-thử)
  - [1. Giới thiệu Eshop](#1-giới-thiệu-eshop)
  - [2. Kiến trúc hệ thống](#2-kiến-trúc-hệ-thống)
  - [3. Luồng hoạt động:](#3-luồng-hoạt-động:)
- [IV. Thiết kế kiểm thử](#iv-thiết-kế-kiểm-thử)
  - [1. Thiết kế kịch bản kiểm thử (Test Scenarios & Workload Model)](#1-thiết-kế-kịch-bản-kiểm-thử-test-scenarios-&-workload-model)
    - [1.1 Tổng quan mô hình tải](#1-1-tổng-quan-mô-hình-tải)
    - [1.2 Smoke test](#1-2-smoke-test)
    - [1.3 Baseline Load Test](#1-3-baseline-load-test)
    - [1.4 Spike Test](#1-4-spike-test)
    - [1.5 Endurance Test](#1-5-endurance-test)
  - [2. Tiêu chí chất lượng dịch vụ SLO](#2-tiêu-chí-chất-lượng-dịch-vụ-slo)
  - [3. Các thành phần nền tảng của một kịch bản kiểm thử tải](#3-các-thành-phần-nền-tảng-của-một-kịch-bản-kiểm-thử-tải)
- [V. Kết quả kiểm thử](#v-kết-quả-kiểm-thử)
  - [5.1 K6](#5-1-k6)
    - [5.1.1. Tổng quan & Nguyên lý hoạt động của k6](#5-1-1-tổng-quan-&-nguyên-lý-hoạt-động-của-k6)
    - [5.1.2. Ứng dụng AI trong quy trình kiểm thử k6 (AI-Augmented Workflow) (Bắt buộc theo Rubric)](#5-1-2-ứng-dụng-ai-trong-quy-trình-kiểm-thử-k6-ai-augmented-workflow-bắt-buộc-theo-rubric)
    - [5.1.3. Thiết kế và Thực thi 3 cấp độ kịch bản trên EShop (3 kịch bản: Cài đặt, Cơ bản, Phức tạp)](#5-1-3-thiết-kế-và-thực-thi-3-cấp-độ-kịch-bản-trên-eshop-3-kịch-bản:-cài-đặt,-cơ-bản,-phức-tạp)
    - [5.1.4. Kết quả thực nghiệm & Phân tích số liệu](#5-1-4-kết-quả-thực-nghiệm-&-phân-tích-số-liệu)
    - [5.1.5. Đánh giá chất lượng dịch vụ (Đối chiếu bảng SLO)](#5-1-5-đánh-giá-chất-lượng-dịch-vụ-đối-chiếu-bảng-slo)
    - [5.1.6. Điểm yếu và Chế độ thất bại của k6 (Tool Weaknesses & Failure Modes) (Bắt buộc theo Rubric T05)](#5-1-6-điểm-yếu-và-chế-độ-thất-bại-của-k6-tool-weaknesses-&-failure-modes-bắt-buộc-theo-rubric-t05)
  - [5.2. JMeter](#5-2-jmeter)
    - [5.2.1. Tổng quan & Nguyên lý hoạt động của JMeter](#5-2-1-tổng-quan-&-nguyên-lý-hoạt-động-của-jmeter)
    - [5.2.2. Ứng dụng AI trong quy trình kiểm thử JMeter](#5-2-2-ứng-dụng-ai-trong-quy-trình-kiểm-thử-jmeter)
    - [5.2.3 Thiết kế và Thực thi 3 cấp độ kịch bản trên EShop](#5-2-3-thiết-kế-và-thực-thi-3-cấp-độ-kịch-bản-trên-eshop)
    - [5.2.4. Kết quả thực nghiệm & Phân tích số liệu](#5-2-4-kết-quả-thực-nghiệm-&-phân-tích-số-liệu)
    - [5.2.5. Đánh giá chất lượng dịch vụ (Đối chiếu bảng SLO)](#5-2-5-đánh-giá-chất-lượng-dịch-vụ-đối-chiếu-bảng-slo)
    - [5.2.6. Điểm yếu và Chế độ thất bại của JMeter](#5-2-6-điểm-yếu-và-chế-độ-thất-bại-của-jmeter)
  - [5.3 Locust](#5-3-locust)
    - [5.3.1 Tổng quan và nguyên lý hoạt động của Locust](#5-3-1-tổng-quan-và-nguyên-lý-hoạt-động-của-locust)
    - [5.3.2 Thiết kế và thực thi kịch bản kiểm thử trên EShop](#5-3-2-thiết-kế-và-thực-thi-kịch-bản-kiểm-thử-trên-eshop)
    - [5.3.3 Đối chiếu SLO Baseline](#5-3-3-đối-chiếu-slo-baseline)
    - [5.3.4 Điểm mạnh, điểm yếu và chế độ thất bại của Locust](#5-3-4-điểm-mạnh,-điểm-yếu-và-chế-độ-thất-bại-của-locust)
- [VI. So sánh](#vi-so-sánh)
  - [6.1. So sánh Đối chiếu Trực tiếp giữa k6, JMeter và Locust](#6-1-so-sánh-đối-chiếu-trực-tiếp-giữa-k6,-jmeter-và-locust)
  - [6.2. Bảng Ma trận So sánh Tổng hợp](#6-2-bảng-ma-trận-so-sánh-tổng-hợp)
  - [6.3. So sánh Kết quả Thực nghiệm Thực tế trên Hệ thống EShop](#6-3-so-sánh-kết-quả-thực-nghiệm-thực-tế-trên-hệ-thống-eshop)
  - [6.4. Quyết định Lựa chọn Công cụ](#6-4-quyết-định-lựa-chọn-công-cụ)
- [VII. Phân tích Bottleneck & Bài học thực tế](#vii-phân-tích-bottleneck-&-bài-học-thực-tế)
  - [7.1 Tổng quan và Phân loại Nút thắt Hiệu năng (Bottleneck Taxonomy)](#7-1-tổng-quan-và-phân-loại-nút-thắt-hiệu-năng-bottleneck-taxonomy)
  - [7.2 Phân tích Điểm nóng Hiệu năng trên Hệ thống Thử nghiệm EShop](#7-2-phân-tích-điểm-nóng-hiệu-năng-trên-hệ-thống-thử-nghiệm-eshop)
  - [7.3. Case Study Thực tế: Sự cố Cụm Cơ sở Dữ liệu MySQL tại GitHub (Tháng 02/2020)](#7-3-case-study-thực-tế:-sự-cố-cụm-cơ-sở-dữ-liệu-mysql-tại-github-tháng-02/2020)
  - [7.4. Đối chiếu So sánh giữa Thực nghiệm EShop và Sự cố GitHub](#7-4-đối-chiếu-so-sánh-giữa-thực-nghiệm-eshop-và-sự-cố-github)
  - [7.5. Giải pháp Cải tiến Kiến trúc & Bài học Thực tiễn](#7-5-giải-pháp-cải-tiến-kiến-trúc-&-bài-học-thực-tiễn)
- [VIII. Đóng góp của AI & Tổng kết](#viii-đóng-góp-của-ai-&-tổng-kết)
  - [8.1. Phạm vi sử dụng AI](#8-1-phạm-vi-sử-dụng-ai)
    - [8.1.1 Chuyển đổi và sinh kịch bản tải](#8-1-1-chuyển-đổi-và-sinh-kịch-bản-tải)
    - [8.1.2 Thiết kế dữ liệu kiểm thử tải](#8-1-2-thiết-kế-dữ-liệu-kiểm-thử-tải)
    - [8.1.3 Thiết lập tiêu chuẩn kiểm định](#8-1-3-thiết-lập-tiêu-chuẩn-kiểm-định)
    - [8.1.4 Phân tích kết quả và giám sát tài nguyên](#8-1-4-phân-tích-kết-quả-và-giám-sát-tài-nguyên)
  - [8.2. Quy trình sử dụng và kiểm chứng đầu ra AI](#8-2-quy-trình-sử-dụng-và-kiểm-chứng-đầu-ra-ai)
  - [8.3. Tổng kết](#8-3-tổng-kết)
- [IX. Tài liệu tham khảo](#ix-tài-liệu-tham-khảo)

# I. Phân Công Công Việc <a id="i-phân-công-công-việc"></a>

| STT | Phân công | MSSV | Thành Viên | Hoàn Thành |
| :---: | ----- | :---: | ----- | :---: |
| 1 | - Phụ trách thực nghiệm Grafana k6  - Thực hiện phần II khái quát - Thực hiện phần IX Tài liệu tham khảo - Kiểm tra và hoàn thiện toàn bộ báo cáo | 23120319 | Trương Thành Phát  | 100% |
| 2 | - Phụ trách thực nghiệm Apache JMeter   - Thực hiện phần III. Hệ thống để kiểm thử - Thực hiện phần VI So sánh - Thực hiện phần VII Phân tích Bottleneck  | 23120327  | Thái Thiên Phú | 100% |
| 3 | - Phụ trách thực nghiệm Locust  - Thực hiện phần II khái quát - Thực hiện phần IV Thiết kế kiểm thử - Thực hiện phần VIII Đóng góp của AI | 23120393 |  Lục Hoàng Tuấn  | 100% |

# II. Khái quát <a id="ii-khái-quát"></a>

## 1. Giới thiệu tổng quan <a id="1-giới-thiệu-tổng-quan"></a>

### 1.1. Bối cảnh <a id="1-1-bối-cảnh"></a>

Trong các hệ thống phần mềm hiện đại, lượng người dùng và số lượng yêu cầu có thể tăng đột biến trong thời gian ngắn (như sự kiện khuyến mãi, đăng ký học phần). Bên cạnh việc đảm bảo tính đúng đắn về chức năng, hệ thống còn phải đáp ứng yêu cầu khắt khe về tốc độ phản hồi, khả năng chịu tải và tính ổn định. Kiểm thử hiệu năng (Performance Testing) là phương pháp bắt buộc để đánh giá sức chịu tải của hệ thống, giúp phát hiện sớm các điểm nghẽn trước khi đưa vào vận hành thực tế.

### 1.2 Lý do chọn đề tài <a id="1-2-lý-do-chọn-đề-tài"></a>

* Hiệu năng gắn liền mật thiết với trải nghiệm người dùng và hiệu quả kinh doanh. 

* Bù đắp lỗ hổng cho kiểm thử chức năng: Một phần mềm chạy đúng chức năng khi test đơn lẻ vẫn có thể bị sập hoàn toàn khi đối mặt với lượng lớn người dùng đồng thời.

* Tính ứng dụng thực tiễn cao: Kiểm thử hiệu năng là mắt xích quan trọng trong quy trình DevOps/CI-CD hiện đại, có thể triển khai thực nghiệm thông qua nhiều công cụ mã nguồn mở phổ biến.

* Tiếp cận xu hướng công nghệ mới: Cho phép kết hợp các công cụ kiểm thử truyền thống với trí tuệ nhân tạo (AI) để tự động hóa việc tạo kịch bản tải và phân tích dữ liệu.

### 1.3. Mục tiêu của seminar <a id="1-3-mục-tiêu-của-seminar"></a>

* Hệ thống hóa các khái niệm nền tảng của Performance Testing, phân biệt rõ vai trò của kiểm thử hiệu năng so với kiểm thử chức năng.

* Hiểu các khái niệm và chỉ số cơ bản liên quan đến hiệu năng.

* Phân biệt các loại Performance Testing.

* Hiểu quy trình thực hiện một Performance Test.

* Biết một số công cụ Performance Testing phổ biến.

* Biết cách phân tích kết quả và xác định bottleneck cơ bản.

* Thực hiện một ví dụ Performance Testing thực tế.

### 1.4 Phạm vi nghiên cứu <a id="1-4-phạm-vi-nghiên-cứu"></a>

| Phân loại | Nội dung chi tiết |
| :--- | :--- |
| **Nội dung nằm trong phạm vi nghiên cứu** | - Cơ sở lý thuyết, các khái niệm, quy trình và chỉ số cốt lõi của Performance Testing.<br>- Các hình thức kiểm thử chính: Load Testing, Stress Testing, Spike Testing và Endurance Testing.<br>- Kiểm thử hiệu năng tầng API/Backend của hệ thống ứng dụng web.<br>- Khảo sát các công cụ phổ biến và thực nghiệm trên các công cụ đại diện: JMeter, k6, Locust.<br>- Đo lường các chỉ số hệ thống, phân tích kết quả và xác định điểm nghẽn.<br>- Ứng dụng AI hỗ trợ sinh kịch bản và phân tích kiểm thử. |
| **Nội dung nằm ngoài phạm vi nghiên cứu** | - Kiểm thử chức năng giao diện người dùng chuyên sâu (UI / Functional Testing).<br>- Kiểm thử an toàn thông tin và bảo mật (Security / Penetration Testing).<br>- Kiểm thử độ khả dụng và trải nghiệm người dùng (Usability Testing).<br>- Tối ưu hóa mã nguồn và tinh chỉnh hạ tầng phần cứng chuyên sâu (Code / Infrastructure Tuning). |

**Bảng 1.1 Phạm vi nghiên cứu của bài Seminar**

## 2. Các khái niệm cơ bản & Chỉ số đo lường <a id="2-các-khái-niệm-cơ-bản-&-chỉ-số-đo-lường"></a>

### 2.1. Khái niệm và bản chất <a id="2-1-khái-niệm-và-bản-chất"></a>

Kiểm thử hiệu năng là quá trình kiểm thử phần mềm phi chức năng, nhằm xác định và đánh giá tốc độ xử lý, thời gian phản hồi, khả năng chịu tải, mức độ sử dụng tài nguyên và tính ổn định của hệ thống dưới một khối lượng công việc xác định.

### 2.2. Các khái niệm cốt lõi <a id="2-2-các-khái-niệm-cốt-lõi"></a>

* Virtual User: Người dùng ảo do công cụ tạo ra để mô phỏng hành vi của người dùng thật.

* Concurrent Users: Số người dùng đồng thời tương tác với hệ thống. Khác với số request gửi đi trong một giây.

* Think Time: Khoảng dừng giữa hai thao tác của người dùng nhằm mô phỏng hành vi thực tế.

* Workload Model: Mô hình phân bổ lưu lượng giữa các chức năng.

* Bottleneck: Vị trí hoặc tài nguyên gây suy giảm hiệu năng của toàn bộ hệ thống.

### 2.3. Các chỉ số đo lường quan trọng <a id="2-3-các-chỉ-số-đo-lường-quan-trọng"></a>

* Response Time: Tổng thời gian từ lúc gửi yêu cầu đến khi nhận toàn bộ phản hồi.

* Latency / TTFB (Time to First Byte): Độ trễ mạng và thời gian xử lý trước khi nhận được byte đầu tiên từ máy chủ.

* Throughput (RPS/TPS): Số yêu cầu hoặc giao dịch hệ thống xử lý thành công trong 1 giây.

* Error Rate: Tỷ lệ phần trăm các yêu cầu thất bại (lỗi 4xx, 5xx, timeout). Thường yêu cầu dưới 1%.

* Phân vị P90 / P95 / P99: Ngưỡng thời gian phản hồi mà 90%, 95%, 99% tổng số yêu cầu (requests) có thời gian phản hồi nhỏ hơn hoặc bằng giá trị đó. Chỉ số này được dùng thay cho giá trị trung bình (Average) để tránh bị sai lệch bởi các giá trị đột biến (outliers)

* Resource Utilization: Mức tiêu hao tài nguyên phần cứng của máy chủ gồm CPU (dưới 80%), RAM, Disk I/O và Network I/O.

### 2.4. Tiêu chí chất lượng dịch vụ <a id="2-4-tiêu-chí-chất-lượng-dịch-vụ"></a>

* SLI: Chỉ số đo lường thực tế từ bài test (ví dụ: P95 = 400ms).

* SLO: Tiêu chí cam kết chất lượng dịch vụ là mục tiêu nội bộ cần đạt 

* SLA: Cam kết dịch vụ mang tính pháp lý với khách hàng.

### 2.5. Quy trình kiểm thử hiệu năng <a id="2-5-quy-trình-kiểm-thử-hiệu-năng"></a>

* Phân tích yêu cầu: Xác định phạm vi, mục tiêu và ngưỡng SLO.

* Lập kế hoạch: Chọn loại kiểm thử, thiết kế workload và tiêu chí đánh giá.

* Chuẩn bị môi trường: Cài đặt ứng dụng, cơ sở dữ liệu và công cụ giám sát (monitoring).

* Xây dựng kịch bản: Viết script, nạp dữ liệu động (data-driven), thêm checkpoint kiểm tra.

* Thực thi kiểm thử: Chạy các kịch bản theo từng cấp độ tải (Load, Stress, Spike...).

* Giám sát hệ thống: Thu thập số liệu hiệu năng và tài nguyên máy chủ theo thời gian thực.

* Phân tích kết quả: So sánh với SLO, tìm nguyên nhân gốc rễ nếu có điểm nghẽn.

* Báo cáo: Tổng hợp dữ liệu, trực quan hóa biểu đồ và đưa ra kết luận.

## 3. Các loại Performance Testing đã áp dụng <a id="3-các-loại-performance-testing-đã-áp-dụng"></a>

### 3.1. Smoke Testing - Kiểm thử tải nhẹ <a id="3-1-smoke-testing-kiểm-thử-tải-nhẹ"></a>

* Mục tiêu: Xác nhận tính sẵn sàng của hệ thống trước khi bơm tải lớn. Kiểm tra độ thông suốt của 7 API nghiệp vụ cốt lõi, xác thực cơ chế trích xuất dữ liệu động (lấy JWT Token sau khi đăng nhập và Order ID sau khi thanh toán) và các điểm kiểm tra tính đúng đắn (Assertions).

* Quy mô tải: 1 – 2 Virtual Users, thực thi trong 1 phút.

### 3.2. Baseline Load Testing - Kiểm thử tải cơ sở <a id="3-2-baseline-load-testing-kiểm-thử-tải-cơ-sở"></a>

* Mục tiêu: Mô phỏng lưu lượng truy cập thông thường trong thực tế để xác lập bộ chỉ số cơ sở (Baseline Metrics gồm P50, P95, Throughput, Error Rate, CPU, RAM), từ đó đối chiếu và thẩm định các tiêu chí cam kết chất lượng dịch vụ.

* Mô hình hành vi: Kết hợp luồng người dùng thực tế với tỷ lệ 70% tìm kiếm danh mục, 25% xem chi tiết sản phẩm và 5% thực hiện thanh toán; bổ sung thời gian nghỉ ngẫu nhiên (Think Time từ 1–3 giây) giữa các thao tác để phản ánh đúng nhịp điệu người dùng thật.

* Quy mô tải: 50 VUs duy trì ổn định trong 5 phút.

### 3.3. Spike Testing - Kiểm thử tải đột biến <a id="3-3-spike-testing-kiểm-thử-tải-đột-biến"></a>

* Mục tiêu: Đánh giá khả năng chịu áp lực và độ đàn hồi của hệ thống khi lưu lượng người dùng tăng đột ngột gấp 10 lần trong thời gian cực ngắn. Thử nghiệm nhằm kiểm tra khả năng tự phục hồi của hệ thống sau đỉnh tải và xác thực hiện tượng nghẽn khóa ghi cơ sở dữ liệu khi nhiều người dùng cùng ghi đơn hàng đồng thời.

* Quy mô xung tải: Duy trì 50 VUs trong 1 phút ban đầu, tăng vọt lên 500 VUs trong 30 giây, giữ đỉnh tải 500 VUs trong 2 phút và hạ tải để quan sát sự hồi phục trong 1 phút 30 giây.

### 3.4. Endurance Testing / Soak Testing - Kiểm thử độ bền bỉ <a id="3-4-endurance-testing-/-soak-testing-kiểm-thử-độ-bền-bỉ"></a>

* Mục tiêu: Đánh giá khả năng duy trì hiệu năng ổn định của hệ thống trong thời gian vận hành liên tục kéo dài. Trọng tâm là phát hiện các khiếm khuyết suy giảm hiệu năng tích tụ âm thầm như hiện tượng rò rỉ bộ nhớ, không giải phóng kết nối mạng hoặc suy giảm tốc độ truy vấn do dữ liệu lưu trữ phình to.

* Quy mô tải: 50 VUs duy trì liên tục trong 30 phút với tỷ lệ tải đọc chiếm chủ đạo (90% tìm kiếm và 10% xem chi tiết).

## 4. Công cụ kiểm thử <a id="4-công-cụ-kiểm-thử"></a>

### 4.1. Nhóm tiến hành khảo sát 6 công cụ: <a id="4-1-nhóm-tiến-hành-khảo-sát-6-công-cụ:"></a>

* Apache JMeter: Công cụ truyền thống phổ biến nhất, dựa trên giao diện đồ họa và kiến trúc đa luồng. Điểm mạnh là hỗ trợ đa giao thức và hệ sinh thái plugin lâu đời; điểm yếu là tiêu tốn nhiều tài nguyên khi chạy tải lớn.

* Grafana k6: Công cụ hiện đại hướng lập trình, viết bằng Go và dùng JavaScript để định nghĩa kịch bản. Điểm mạnh là cực kỳ nhẹ, tối ưu cho đường ống CI/CD và rất dễ tích hợp với AI.

* Gatling: Công cụ hiệu năng cao dựa trên JVM với kiến trúc bất đồng bộ không chặn I/O. Điểm mạnh là khả năng mô phỏng lượng tải lớn và tự động xuất báo cáo đồ thị chi tiết.

* Locust: Công cụ mã nguồn mở viết kịch bản bằng Python thuần túy. Điểm mạnh là dễ tiếp cận, linh hoạt và hỗ trợ triển khai kiểm thử phân tán rất đơn giản.

* Artillery: Công cụ hiện đại chạy trên nền tảng Node.js, sử dụng cấu hình YAML/JSON kết hợp JavaScript, tối ưu hóa cho kiểm thử API, microservices và môi trường đám mây.

* Akamas: Nền tảng kỹ thuật hiệu năng thế hệ mới ứng dụng học tăng cường để tự động hóa việc dò tìm và tinh chỉnh cấu hình hệ thống nhằm tối ưu hiệu năng mà không cần can thiệp thủ công.

| Tiêu chí  | Apache JMeter  | Grafana k6  | Locust  | Gatling  | Artillery  | Akamas  |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| **Ngôn ngữ script**  | XML + Groovy/BeanShell  | JavaScript (ES6)  | Python  | Java / Scala DSL  | YAML + JavaScript  | YAML (study config)  |
| **GUI**  | Có (thiết kế + chạy)  | Không  | Web UI (monitoring)  | Không  | Không  | Web UI (config)  |
| **Giao thức**  | HTTP, FTP, JDBC, JMS, LDAP, SOAP, TCP  | HTTP, WS, gRPC  | HTTP (mở rộng custom)  | HTTP, WS, JMS  | HTTP, WS, Socket.io, gRPC  | N/A  |
| **Mô hình VU**  | 1 Thread / VU (~7MB)  | 1 Goroutine / VU (~4KB)  | 1 Greenlet / VU  | Actor model (async)  | Event-driven async  | N/A (orchestrator)  |
| **Built-in SLO Threshold**  | cần plugin  | thresholds  | assertions  | cần custom  | ensure plugin  | (optimization goal)  |
| **Community**  | Rất lớn  | Mạnh  | Lớn (Cộng đồng Python) | Mạnh (Hệ sinh thái JVM) | Đang phát triển  | Nhỏ |

  **Bảng 2.1: Bảng so sánh 6 công cụ kiểm thử**

### 4.2. Vai trò của các công cụ trong dự án <a id="4-2-vai-trò-của-các-công-cụ-trong-dự-án"></a>

* Công cụ thực nghiệm chính: Grafana k6 (công cụ chủ lực kết hợp AI), Apache JMeter (công cụ truyền thống để đối chiếu)

* Công cụ dự phòng và khảo sát mở rộng: Locust (dự phòng cho bài toán phân tán), Artillery và Akamas (nghiên cứu mở rộng về xu hướng DevOps và AI trong kiểm thử).

### 4.3. Hướng tiếp cận ứng dụng AI (AI-Augmented Testing) <a id="4-3-hướng-tiếp-cận-ứng-dụng-ai-ai-augmented-testing"></a>

* Tự động sinh kịch bản và dữ liệu kiểm thử: Sử dụng LLM để chuyển đổi các tệp ghi vết mạng hoặc tài liệu API thành kịch bản k6 hoàn chỉnh; đồng thời sinh dữ liệu người dùng ảo đa dạng.

* Tinh chỉnh và kiểm toán kịch bản : Ứng dụng AI để rà soát kịch bản, tự động bổ sung thời gian nghỉ của người dùng và chuẩn hóa tỷ lệ phân bổ lưu lượng theo đúng mô hình hành vi thực tế.

* Hỗ trợ phân tích kết quả: Nạp các chỉ số đo lường (P95, Throughput, mã lỗi) và log hệ thống vào AI để nhận diện bất thường, giải thích nguyên nhân gây ra điểm nghẽn và gợi ý phương án khắc phục.

# III. Hệ thống để kiểm thử <a id="iii-hệ-thống-để-kiểm-thử"></a>

## 1. Giới thiệu Eshop <a id="1-giới-thiệu-eshop"></a>

EShop là ứng dụng thương mại điện tử dùng trong môi trường học tập. Các chức năng liên quan đến phạm vi kiểm thử gồm tìm kiếm sản phẩm, xem chi tiết, đăng nhập, tạo đơn và xem lịch sử đơn hàng. Mục tiêu của thực nghiệm là đánh giá hành vi HTTP API dưới mô hình tải xác định, đồng thời kiểm tra tính hợp lệ của kịch bản trước khi tăng tải.

## 2. Kiến trúc hệ thống <a id="2-kiến-trúc-hệ-thống"></a>

**EShop gồm 5 thành phần chính:**

| Thành phần | Công nghệ | Chức năng |
| ----- | ----- | ----- |
| Frontend Web | React, Vite, Tailwind CSS | Giao diện mua sắm |
| Web Admin | React, Vite, Tailwind CSS | Giao diện quản trị |
| Mobile App | React Native, Expo | Ứng dụng di động |
| Backend API | Node.js, Express | Xử lý yêu cầu và nghiệp vụ |
| Database | SQLite | Lưu trữ dữ liệu |

**Bảng 3.1 Các thành phần của EShop**

## 3. Luồng hoạt động: <a id="3-luồng-hoạt-động:"></a>

Khi người dùng thực hiện một thao tác, giao diện gửi yêu cầu đến Backend API. Backend xử lý nghiệp vụ, truy xuất SQLite nếu cần và trả kết quả về giao diện.

**API Endpoint sử dụng kiểm thử. Chúng là 1 luồng hoàn chỉnh hành vi mua hàng của User:**

| Method  | Endpoint  | Vai trò  |
| :---- | :---- | :---- |
| POST  | /api/login  | Xác thực và lấy JWT  |
| GET  | /api/products?search=...  | Tìm kiếm sản phẩm |
| GET  | /api/products/{id}  | Chi tiết sản phẩm  |
| POST  | /api/checkout  | Tạo đơn hàng |
| GET  | /api/orders/my-orders  | Kiểm tra các đơn đã tạo  |

**Bảng 3.2 Các endpoint thực hiện kiểm thử**

# IV. Thiết kế kiểm thử <a id="iv-thiết-kế-kiểm-thử"></a>

## 1. Thiết kế kịch bản kiểm thử (Test Scenarios & Workload Model) <a id="1-thiết-kế-kịch-bản-kiểm-thử-test-scenarios-&-workload-model"></a>

### 1.1 Tổng quan mô hình tải <a id="1-1-tổng-quan-mô-hình-tải"></a>

Nhóm tập trung vào việc xem danh sách hoặc tìm sản phẩm, mở trang chi tiết và thực hiện thao tác mua hàng. Trong mô hình dự kiến, nhóm chia tỷ lệ lần lượt là 70%, 25% và 5%. Tỷ lệ này do nhóm đưa ra để mô phỏng việc người dùng thường xem và tìm sản phẩm nhiều hơn đặt hàng.

Giữa các thao tác, người dùng ảo được thiết lập nghỉ khoảng 1–3 giây (thời gian suy nghĩ). Việc này giúp bài kiểm thử gần hơn với cách người dùng thao tác thông thường. Nhóm cố gắng sử dụng cùng luồng nghiệp vụ và thông số tải khi chạy k6, JMeter và Locust để có cơ sở so sánh. 

### 1.2 Smoke test <a id="1-2-smoke-test"></a>

Đầu tiên, nhóm chạy thử với số người dùng nhỏ để xem EShop và kịch bản có hoạt động hay không. Ở bước này, nhóm kiểm tra địa chỉ API, mã phản hồi, dữ liệu trả về và khả năng lưu kết quả của công cụ. Nếu ngay từ bước đầu đã có lỗi, nhóm sẽ sửa rồi mới chuyển sang thử tải cao hơn. Nhóm thiết lập 1–2 người dùng ảo (VUs), chạy trong 1 phút, mỗi bước đăng nhập → tìm kiếm → xem chi tiết → thanh toán được chạy thử để xác nhận script và dữ liệu hoạt động.

### 1.3 Baseline Load Test <a id="1-3-baseline-load-test"></a>

Sau bước chạy thử, nhóm sử dụng mức tải **50 người dùng** ảo (VUs) trong **5 phút** . Mục đích của kịch bản này là biết EShop phản hồi như thế nào khi lượng truy cập ở mức đã chọn. Các số liệu thu được sẽ là mốc để so sánh với những kịch bản tiếp theo. Nhóm quan tâm nhiều đến **P95** (thời gian mà 95% yêu cầu phản hồi không vượt quá), số yêu cầu xử lý trong một giây và tỷ lệ lỗi.

### 1.4 Spike Test <a id="1-4-spike-test"></a>

Nhóm tạo tình huống lượng người dùng tăng nhanh theo 4 giai đoạn: **giữ 50 VUs trong 1 phút**, **tăng từ 50 lên 500 VUs trong 30 giây**, **giữ 500 VUs trong 2 phút**, sau đó **giảm tải** và **theo dõi phục hồi trong 1 phút 30 giây**. Kịch bản này giúp nhóm quan sát xem khi nhiều người cùng truy cập thì EShop có bị chậm, xuất hiện lỗi hoặc mất khả năng phục hồi hay không. Nhóm sẽ xem riêng kết quả ở giai đoạn trước khi tăng tải, lúc tải cao nhất và sau khi giảm tải.

### 1.5 Endurance Test <a id="1-5-endurance-test"></a>

Với kịch bản này, nhóm dự kiến duy trì **50 người dùng ảo (VUs)** trong **30 phút**, với **90% thao tác tìm kiếm/danh sách sản phẩm và 10% xem chi tiết sản phẩm**. Nhóm muốn xem hệ thống có tiếp tục hoạt động ổn định hay không khi phải xử lý yêu cầu liên tục. Kết quả đầu và cuối bài thử được so sánh để xem thời gian phản hồi hoặc tỷ lệ lỗi có tăng dần không. Vì thời gian thực hành có giới hạn, nhóm chỉ đánh giá trong khoảng thời gian đã chạy.

## 2. Tiêu chí chất lượng dịch vụ SLO <a id="2-tiêu-chí-chất-lượng-dịch-vụ-slo"></a>

**Bảng SLO**

| Chỉ số | Mục tiêu nhóm đặt ra | Ý nghĩa |
| ----- | ----- | ----- |
| P95 | Dưới 500 ms | 95% yêu cầu phản hồi dưới 500 ms |
| Tỷ lệ lỗi HTTP | Không quá 1% | Hạn chế yêu cầu thất bại |
| Thông lượng | 20–40 request/giây | Số yêu cầu hệ thống xử lý trong một giây |
| CPU Backend | Trung bình dưới 80% khi Baseline | Theo dõi tải xử lý |
| RAM tiến trình Node.js | Dưới 300 MB ở cuối Baseline | Theo dõi sử dụng bộ nhớ |

**Bảng 4.1 Các tiêu chí chất lượng dịch vụ**

## 3. Các thành phần nền tảng của một kịch bản kiểm thử tải <a id="3-các-thành-phần-nền-tảng-của-một-kịch-bản-kiểm-thử-tải"></a>

*  **Record & Playback (Ghi nhận và Tái hiện)**

  * **Định nghĩa:** Là kỹ thuật ghi lại toàn bộ chuỗi yêu cầu HTTP/HTTPS thực tế phát sinh khi người dùng thao tác trên trình duyệt hoặc ứng dụng (thông qua Proxy hoặc tệp vết mạng HAR), sau đó chuyển đổi thành mã kịch bản để công cụ kiểm thử có thể tự động phát lại (playback) hàng loạt với số lượng lớn người dùng ảo.

  * **Mục đích:** Giúp tái hiện chính xác cấu trúc gói tin thực tế (Headers, Cookies, Query parameters, Payloads) mà không phải tốn công viết thủ công từng API từ đầu.

* **Data-driven Testing (Kiểm thử hướng dữ liệu)**

  * **Định nghĩa:** Là kỹ thuật tách rời hoàn toàn mã logic kịch bản (Test Logic) khỏi tập dữ liệu kiểm thử (Test Data). Kịch bản sẽ tự động đọc dữ liệu từ các nguồn ngoại vi (tệp .csv, .json hoặc cơ sở dữ liệu) và nạp vào các biến tham số trong quá trình thực thi.

  * **Mục đích:**

    * Cấp phát dữ liệu độc lập cho từng người dùng ảo (như tài khoản đăng nhập, thông tin giỏ hàng), tránh vi phạm các ràng buộc nghiệp vụ (ví dụ: mã coupon chỉ được dùng 1 lần/người).

    * Tránh hiện tượng máy chủ trả về kết quả ảo từ bộ nhớ đệm (Cache) do tất cả người dùng ảo cùng truy vấn một dữ liệu giống hệt nhau.

* **Checkpoints & Assertions (Điểm kiểm tra và Ngưỡng cam kết)**

  * **Định nghĩa:** Là các điều kiện logic được nhúng trực tiếp vào kịch bản nhằm tự động thẩm định tính đúng đắn của phản hồi từ máy chủ khi đang chịu tải.

  * **Mục đích:**

    * Kiểm định nội dung (Deep Assertions): Kiểm tra cả mã trạng thái HTTP (200 OK) lẫn nội dung bên trong phản hồi (có chứa JWT Token, có orderId hợp lệ không) để tránh bẫy "báo thành công giả mạo" (khi server bị lỗi nghiệp vụ nhưng vẫn trả về mã 200).

    * Ngưỡng cam kết (Thresholds / SLO): Thiết lập các chỉ tiêu chất lượng (ví dụ: P95 < 200ms, Tỷ lệ lỗi < 1%) để công cụ tự động kết luận bài test là ĐẠT (PASS) hay HỎNG (FAIL).

# V. Kết quả kiểm thử <a id="v-kết-quả-kiểm-thử"></a>

## 5.1 K6 <a id="5-1-k6"></a>

### 5.1.1. Tổng quan & Nguyên lý hoạt động của k6 <a id="5-1-1-tổng-quan-&-nguyên-lý-hoạt-động-của-k6"></a>

1. **Khái niệm & Kiến trúc lõi:**

* **Khái niệm:**

  Grafana k6 (tiền thân là **Load Impact**) là công cụ kiểm thử hiệu năng và đo tải mã nguồn mở hiện đại, được thiết kế theo định hướng "Developer-centric" (lấy lập trình viên làm trung tâm) và triết lý "Testing as Code" (Kiểm thử như mã nguồn).

  Khác với các công cụ kiểm thử truyền thống vốn phụ thuộc nặng nề vào giao diện đồ họa (GUI) phức tạp hoặc các tệp cấu hình XML cồng kềnh, k6 cho phép kỹ sư hiệu năng định nghĩa toàn bộ kịch bản kiểm thử, mô hình tải và các tiêu chí chất lượng bằng JavaScript hiện đại (ES6+). Kịch bản của k6 được quản lý phiên bản qua Git, tích hợp mượt mà vào đường ống CI/CD (GitHub Actions, GitLab CI), và có thể chạy hoàn toàn tự động thông qua giao diện dòng lệnh (CLI).

* **Kiến trúc:**

  * **Lõi động cơ (Core Engine) viết bằng Go (Golang):**

  Toàn bộ các tác vụ nặng về tài nguyên hệ thống như: khởi tạo và duy trì các kết nối mạng TCP/HTTP, quản lý socket, đồng hồ đếm thời gian thực và tổng hợp dữ liệu thống kê (Metrics Aggregation) đều được xử lý trực tiếp bằng mã máy gốc (native code) của ngôn ngữ Go.

  Điều này giúp k6 đạt hiệu năng mạng cực đại, độ trễ xử lý nội bộ ở mức micro-giây và hoàn toàn triệt tiêu các vấn đề tiêu tốn tài nguyên hay hiện tượng tạm dừng dọn rác (Stop-the-world Garbage Collection) vốn thường gặp trên các nền tảng dựa trên máy ảo Java (JVM).

  * **Tầng thực thi kịch bản (Scripting Runtime) với Goja:**

  k6 không chạy trên môi trường Node.js hay Chrome V8 mà tích hợp sẵn Goja – một bộ thông dịch JavaScript thuần (Pure Go JavaScript Engine).

  Lựa chọn này giúp k6 duy trì kích thước tệp thực thi siêu gọn (chỉ là một file nhị phân độc lập duy nhất), không đòi hỏi môi trường cài đặt phụ thuộc phức tạp và tối ưu hóa việc nhúng trực tiếp vào các tiến trình Go.

* **Mô hình Người dùng ảo: Goroutines & OS Threads**

  Điểm khác biệt quan trọng nhất về mặt kiến trúc giữa k6 và các công cụ thế hệ cũ (như Apache JMeter) nằm ở cơ chế mô phỏng người dùng ảo (Virtual Users - VUs):

  * **Mô hình của JMeter (Thread-per-VU Model)**

    * Trong JMeter, mỗi người dùng ảo được ánh xạ trực tiếp với một luồng hệ điều hành (OS Thread) của máy ảo Java.

    * Mỗi Thread tiêu tốn từ 1 MB đến vài MB bộ nhớ RAM cho Thread Stack. Khi quy mô tải tăng lên hàng nghìn VUs, hệ điều hành phải liên tục thực hiện cơ chế chuyển đổi ngữ cảnh (Context Switching) giữa hàng nghìn luồng ở mức kernel. Chi phí chuyển đổi ngữ cảnh quá lớn làm CPU của máy phát tải bị nghẽn nghiêm trọng, dẫn đến việc đo đạc độ trễ bị sai lệch hoặc máy chủ kiểm thử bị sập do cạn kiệt bộ nhớ (java.lang.OutOfMemoryError).

  * **Mô hình của k6 (Goroutine-based VU Model):**

    * Trong k6, mỗi Virtual User được điều phối như một Goroutine siêu nhẹ trong không gian người dùng (User-space) của Go Runtime.

    * Một Goroutine khi khởi tạo chỉ tiêu tốn khoảng 2 KB – 4 KB bộ nhớ RAM (nhỏ hơn hàng trăm lần so với OS Thread). Trình điều phối của Go (Go Runtime Scheduler) tự động phân bổ và ghép các Goroutines này lên các nhân CPU thực tế mà không cần gọi các lệnh ngắt tốn kém của hệ điều hành.

2. **Một số khái niệm quan trọng**

* **Checks (Assertions / Checkpoints):** Là cơ chế kiểm tra điều kiện đúng/sai của phản hồi HTTP ngay trong lúc chạy tải (ví dụ: kiểm tra mã trạng thái HTTP 200, kiểm tra dữ liệu trả về có chứa JWT token hay không). Khác với kiểm thử chức năng, khi một check thất bại, k6 không dừng kịch bản mà ghi nhận lại tỷ lệ thành công/thất bại để thống kê.

* **Thresholds (Ngưỡng đánh giá SLO):** Là cơ chế cho phép định nghĩa các tiêu chí chấp nhận về mặt hiệu năng (Service Level Objectives - SLO) ngay dưới dạng mã nguồn trong biến options. Nếu bất kỳ chỉ số nào vượt ngưỡng (ví dụ: P95 < 500ms hoặc tỷ lệ lỗi < 1), k6 sẽ tự động đánh dấu bài kiểm thử là FAILED và trả về mã thoát khác 0 (non-zero exit code), phục vụ đắc lực cho quy trình tự động hóa CI/CD.

* **Scenarios & Executors (Kịch bản & Bộ điều phối tải):** Thành phần định nghĩa cách thức k6 sinh tải và điều phối VUs theo thời gian (tăng tải từ từ ramping-vus, giữ tải cố định constant-vus, hoặc điều phối theo tốc độ request cố định).

* **Các chỉ số đo lường cốt lõi (Built-in Metrics):**

  * **`http_req_duration`:** Tổng thời gian phản hồi (Response Time) của một request, được thống kê qua trung vị (P50) và các phân vị P90, P95, P99 (90%, 95%, 99% số mẫu không vượt quá giá trị tương ứng). 

  * **`http_req_waiting`:** Thời gian chờ trước khi nhận được byte phản hồi đầu tiên từ máy chủ (TTFB - độ trễ/Latency). 

  * **`http_reqs`:** Tổng số lượng request xử lý được trong một khoảng thời gian (Throughput - request/giây). 

  * **`http_req_failed`:** Tỷ lệ request hoặc giao dịch thất bại (Error Rate) theo ngưỡng cấu hình. 

3. **Vòng đời k6 (Test Lifecycle)**

   **Một kịch bản k6 tiêu chuẩn gồm 4 giai đoạn:** 

* **Init stage (Khởi tạo):** Chạy một lần duy nhất trên mỗi VU trước khi vào bài test, dùng để nạp thư viện (http, check, sleep), đọc tệp dữ liệu ngoài (CSV/JSON) và khai báo cấu hình bài test (export const options).

* **Setup stage (Thiết lập - tùy chọn):** Chạy một lần cho toàn bộ bài test để chuẩn bị môi trường hoặc lấy dữ liệu dùng chung.

* **VU stage (export default function):** Hàm chính chứa kịch bản hành vi người dùng, được các VUs lặp đi lặp lại liên tục trong suốt thời lượng kiểm thử (duration/stages).

* **Teardown stage (Dọn dẹp - tùy chọn):** Xử lý dữ liệu sau khi toàn bộ quá trình chạy tải kết thúc.

4. **Thực hiện 3 cơ chế cốt lõi trong tự động hóa kiểm thử với k6:**

* **Record & Playback: Chuyển đổi từ tệp eshop_session.har.**

  * Mở trình duyệt (Google Chrome), kích hoạt Developer Tools (F12) → tab Network → bật tùy chọn Keep log.

  * Thực hiện thao tác thủ công một chu trình mua hàng hoàn chỉnh gồm 7 API cốt lõi: Đăng nhập (*/api/login*) → Tìm kiếm danh mục (*/api/products*) → Xem chi tiết sản phẩm (*/api/products/:id*) → Thêm vào giỏ hàng (*/api/cart*) → Áp mã giảm giá (*/api/apply-coupon*) → Thanh toán đơn hàng *(/api/checkout*) → Tra cứu lịch sử đơn *(/api/orders/my-orders)*.

  * Xuất toàn bộ phiên làm việc ra tệp vết mạng *eshop_session.har* 

* **Data-driven: Tối ưu hóa bộ nhớ với SharedArray nạp từ users.csv.**

  * Trong EShop, mã giảm giá (*SAVE10, WELCOME*) có chính sách cơ sở dữ liệu khắt khe: *max_uses_per_user = 1* (mỗi người dùng chỉ được sử dụng mã một lần duy nhất).

  * Nếu 50 hay 500 Virtual Users cùng dùng chung một tài khoản mẫu *(user@example.com)*, chỉ có *VU* đầu tiên thanh toán thành công, toàn bộ 499 VUs còn lại sẽ nhận về lỗi 400 Bad Request: **"Mã giảm giá đã được sử dụng"**. Điều này làm sai lệch hoàn toàn kết quả đo đạc tỷ lệ lỗi và năng lực xử lý đơn hàng của hệ thống.

  * **→ Giải pháp:**

    * Khởi tạo dữ liệu người dùng độc lập: Nhóm viết script *seed_users.js* sinh tự động tài khoản trực tiếp vào cơ sở dữ liệu *database.sqlite* và xuất ra tệp *users.csv*.

    * Ban đầu, nhóm chỉ seed 101 tài khoản (đủ cho bài Baseline 50 VUs). Tuy nhiên, khi nâng cấp lên bài Spike Test (500 VUs), việc chia sẻ 101 tài khoản khiến trung bình 5 VUs dùng chung 1 tài khoản tại cùng thời điểm, tái diễn lỗi trùng mã giảm giá.

    * Tối ưu hóa bộ nhớ với SharedArray: k6 chạy mỗi VU trong một môi trường cô lập. Nếu nạp tệp CSV theo cách thông thường, 500 VUs sẽ nhân bản 500 mảng dữ liệu vào RAM, gây nguy cơ tràn bộ nhớ máy phát tải. Sử dụng SharedArray từ module k6/data kết hợp papaparse giúp nạp tệp users.csv vào RAM duy nhất một lần ở chế độ Read-Only, 500 VUs cùng chia sẻ chung một vùng nhớ.

* **Checkpoints: Cú pháp check() và khối options.thresholds tự động hóa phán quyết SLO.**

  * **Giải pháp chống lỗi "Thành công giả mạo" (Tránh bẫy Silent HTTP 200):**

    * Trong môi trường tải cao, backend có thể bị nghẽn khóa ghi cơ sở dữ liệu hoặc lỗi logic ngầm. Máy chủ vẫn trả về mã **200 OK** nhưng phần thân (Body) lại chứa lỗi nghiệp vụ. Nếu script chỉ kiểm tra nông *r.status === 200*, k6 vẫn báo tỷ lệ thành công 100%.

    * Nhóm đã thiết lập hệ thống Deep Assertions (kiểm định sâu nội dung) cho toàn bộ 7 API:

      * Đăng nhập: Bắt buộc phải có token hợp lệ và độ dài > 0.

      * Áp mã giảm giá: Phải trả về số tiền chiết khấu discount > 0.

      * Thanh toán đơn hàng: Phải sinh ra mã đơn hàng hợp lệ orderId !== undefined.

![][image2]

* **Thiết lập Thresholds tự động hóa thẩm định SLO**

  Nhóm định nghĩa các ngưỡng cam kết chất lượng trực tiếp trong mã kịch bản để k6 tự động phán quyết ĐẠT (PASS) hay HỎNG (FAIL) ngay khi kết thúc bài test mà không cần đối chiếu thủ công:

![][image3]

### 5.1.2. Ứng dụng AI trong quy trình kiểm thử k6 (AI-Augmented Workflow) (Bắt buộc theo Rubric) <a id="5-1-2-ứng-dụng-ai-trong-quy-trình-kiểm-thử-k6-ai-augmented-workflow-bắt-buộc-theo-rubric"></a>

1. **Quy trình sinh kịch bản tự động bằng AI (Prompting from HAR & Spec)**

* **Phương pháp thực hiện:**

  Thay vì viết mã k6 thủ công từ đầu, em trích xuất thông số từ tệp ***eshop_session.har*** kết hợp với tài liệu API của EShop để xây dựng câu lệnh định hướng (Prompt) cho mô hình ngôn ngữ lớn (LLM - Claude / ChatGPT).

> *""I am performance testing an EShop backend (Node.js + SQLite) running at http://localhost:3000 using Grafana k6. Here are the main APIs: POST /api/login, GET /api/products?search=..., GET /api/products/:id, POST /api/apply-coupon, POST /api/checkout, GET /api/orders/my-orders. Write a realistic mixed-workload k6 script for a baseline load of 50 VUs for 5 minutes with distribution: 70% search/list, 25% product detail, and 5% checkout. Include SLO thresholds: P95 < 500ms and error rate < 1%."."*

* **Kết quả sinh ra:**

  AI đã xuất ra kịch bản ban đầu ***k6-eshop/ai_generated_raw.js*** trong vài giây với đầy đủ cấu trúc khung của k6 (import thư viện, hàm export default, các khối gọi http.post, http.get).

2. **Kiểm toán và phản biện kết quả của AI**

   Mặc dù kịch bản do AI sinh ra trông rất hoàn chỉnh về mặt cú pháp JavaScript, nhưng khi tiến hành kiểm toán mã nguồn (Code Audit) đối chiếu trực tiếp với mã nguồn backend ***(eshop-sut/backend/server.js)***, thì đã phát hiện 4 lỗi sai lệch thực tế nghiêm trọng (Factual Errors & Silent Assumptions) khiến kịch bản hoàn toàn không thể thực thi thành công:

| STT | Lỗi sai phát hiện | Bản chất giả định sai lầm của AI (Silent Assumption) | Hậu quả thực tế khi chạy tải |
| :---: | :---- | :---- | :---- |
| 1 | Sai lệch quy chuẩn đặt tên Payload | AI giả định payload của API POST ***/api/checkout*** dùng chuẩn ***camelCase (userId, shippingAddress, cartItems).*** Trong khi mã nguồn Backend quy định nghiêm ngặt chuẩn ***snake_case (user_id, shipping_address, items).*** | Backend không bóc tách được trường dữ liệu, từ chối toàn bộ yêu cầu với mã lỗi ***400 Bad Request.*** |
| 2 | Thiếu trường dữ liệu nghiệp vụ bắt buộc | Khi gọi API POST ***/api/apply-coupon,*** AI chỉ truyền duy nhất mã coupon: { ***code: 'SAVE10' }***. Thực tế backend cần trường ***total_amount*** để kiểm tra điều kiện áp dụng giá trị đơn hàng tối thiểu. | 100% request áp mã coupon bị thất bại (HTTP 400), làm đứt gãy luồng thanh toán phía sau. |
| 3 | Lỗi bỏ sót API nghiệp vụ cốt lõi | AI nhảy cóc thẳng từ xem chi tiết sang checkout mà bỏ qua hoàn toàn API giỏ hàng (`POST /api/cart`), làm luồng người dùng mất tính chân thực và bỏ sót việc đo tải cho tầng giỏ hàng | Phi logic, vì Business Flow của hệ thống là buộc phải thêm vào giỏ hàng, và vào giỏ hàng để checkout. Không có ***button mua ngay*** ở giao diện ***detail*** của ***product***. |
| 4 | Bỏ quên kiểm thử hướng dữ liệu (Data-driven) | AI cấu hình toàn bộ các người dùng ảo (VUs) sử dụng chung duy nhất một tài khoản tĩnh (**user@example.com**). | Vi phạm ràng buộc cơ sở dữ liệu ***max_uses_per_user = 1*** của EShop. Chỉ 1 VU đầu tiên thanh toán thành công, toàn bộ các VUs còn lại bị lỗi xung đột mã giảm giá. |

   **Bảng 5.1 Bảng phân tích kiểm toán các lỗi do AI sinh ra**

### 5.1.3. Thiết kế và Thực thi 3 cấp độ kịch bản trên EShop (3 kịch bản: Cài đặt, Cơ bản, Phức tạp) <a id="5-1-3-thiết-kế-và-thực-thi-3-cấp-độ-kịch-bản-trên-eshop-3-kịch-bản:-cài-đặt,-cơ-bản,-phức-tạp"></a>

1. **Kịch bản Cấp độ 1 (Cài đặt & Sanity Check): Smoke Test (*smoke_test.js*)**

* Mục tiêu thử nghiệm:

  * Xác nhận việc cài đặt công cụ k6 trên máy trạm thành công, thông suốt kết nối mạng đến máy chủ EShop (`http://localhost:3000`).

  * Kiểm tra tính đúng đắn về mặt logic của mã kịch bản: đảm bảo cả 7 API đều trả về HTTP 200, cơ chế tương quan dữ liệu động (bóc tách JWT Token từ Login và truyền vào Header) hoạt động hoàn hảo trước khi bơm tải lớn.

* Cấu hình kịch bản (k6 Options):

  * Quy mô tải: 1 Virtual User (VU) thực thi liên tục trong 1 phút (hoặc 1 vòng lặp tuần tự).

* Luồng thực thi & Đặc điểm kỹ thuật:

  * VU thực thi tuần tự luồng mua sắm khép kín: Đăng nhập → Tìm kiếm sản phẩm → Xem chi tiết → Thêm giỏ hàng → Áp mã giảm giá → Đặt hàng → Tra cứu lịch sử đơn hàng.

  * Nhúng 13 điểm kiểm định (Checkpoints) kiểm tra cả mã HTTP 200 và dữ liệu JSON trả về.

* Kết quả nghiệm thu:

  * Đạt kết quả tuyệt đối: 13/13 checks Passed (100%), tỷ lệ lỗi HTTP 0.00%, thời gian phản hồi P95 = 10.34 ms (đáp ứng xuất sắc ngưỡng cho phép < 500 ms). Kịch bản đủ điều kiện sẵn sàng để tăng tải.

2. **Kịch bản Cấp độ 2 (Cơ bản - Tải ngày thường): Baseline Load Test *(baseline_load.js)***

* Mục tiêu thử nghiệm:

  * Mô phỏng lưu lượng truy cập thực tế trong ngày làm việc bình thường của hệ thống EShop.

  * Thu thập bộ số liệu cơ sở (Baseline Metrics gồm P50, P90, P95, P99, Throughput, CPU, RAM) làm thước đo chuẩn để đối chiếu và nghiệm thu 5 chỉ tiêu cam kết chất lượng dịch vụ (SLO).

* Mô hình phân bổ tải thực tế (Realistic Workload Model 70–25–5):

  * Trong thương mại điện tử, không phải người dùng nào vào trang web cũng mua hàng. Nhóm áp dụng hàm số ngẫu nhiên (***Math.random())*** để điều hướng hành vi của 50 VUs theo tỷ lệ thực tế:

    * 70% Lưu lượng: Người dùng tìm kiếm và duyệt danh mục sản phẩm (***GET /api/products?search=...)***.

    * 25% Lưu lượng: Người dùng xem chi tiết sản phẩm cụ thể (**GET /api/products/:id**).

    * 5% Lưu lượng: Người dùng thực hiện chu trình mua hàng đầy đủ (Thêm giỏ → Áp mã → Checkout → Xem lịch sử).

  * Thời gian suy nghĩ (Think Time): Chèn khoảng nghỉ ngẫu nhiên sleep(Math.random() * 2 + 1) (từ 1 đến 3 giây) giữa các hành vi để mô phỏng nhịp điệu đọc màn hình của người dùng thật.

* Cấu hình kịch bản (k6 Options):

  * Tải duy trì: 50 VUs chạy trong 5 phút (30s tăng tải → 4 phút giữ ổn định 50 VUs → 30s giảm tải về 0).

  * Cấp phát dữ liệu: Tích hợp SharedArray ánh xạ 1:1 từ users.csv (601 tài khoản) để ngăn chặn hoàn toàn lỗi trùng mã coupon.

* Kết quả đo đạc chính:

  * Xử lý thành công 7,457 requests, thông lượng trung bình đạt 24.75 req/s, độ trễ P95 = 2.64 ms, tỷ lệ lỗi 0.00%, tạo thành công 293 đơn hàng, RAM Node.js ổn định ở mức 87MB. Toàn bộ các chỉ số đều đạt chuẩn cam kết SLO.

3. **Kịch bản Cấp độ 3 (Phức tạp - Sốc tải & Giới hạn): Spike & Stress Test (spike_test.js)**

* Mục tiêu thử nghiệm:

  * Đánh giá khả năng chịu sốc tải và độ đàn hồi (Elasticity/Resilience) của hệ thống EShop khi lưu lượng truy cập tăng vọt đột ngột gấp 10 lần tải bình thường (từ 50 lên 500 VUs trong 30 giây), mô phỏng sự kiện mở bán chớp nhoáng (Flash Sale Black Friday).

  * Kiểm tra xem sau cơn sốc tải, hệ thống có tự phục hồi (Self-healing) về trạng thái bình thường hay bị đơ cứng (Hang) do nghẽn tài nguyên.

  * Thử thách giới hạn chịu đựng (Stress Test) của cơ chế khóa ghi đơn luồng (Single-writer Lock) của cơ sở dữ liệu SQLite dưới áp lực hàng trăm yêu cầu thanh toán đồng thời.

* Cấu hình 4 giai đoạn xung tải (Ramping Stages):

  * Giai đoạn 1 (Warm-up - 1 phút): Duy trì ổn định ở mức tải nền 50 VUs.

  * Giai đoạn 2 (Spike Ramp-up - 30 giây): Tải tăng vọt dốc đứng từ 50 lên 500 VUs.

  * Giai đoạn 3 (Peak Stress - 2 phút): Giữ nguyên áp lực tối đa 500 VUs để kiểm tra sức chịu đựng của CPU và I/O cơ sở dữ liệu.

  * Giai đoạn 4 (Recovery - 1 phút 30 giây): Hạ tải nhanh về 0 VU để quan sát khả năng giải phóng tài nguyên và tự phục hồi của hệ thống.

* Hiện tượng kỹ thuật ghi nhận được:

  * Hệ thống xử lý thành công 59,954 requests, thông lượng trung bình đạt 199.38 req/s, tạo thành công 2,604 đơn hàng vào SQLite mà không có request nào bị lỗi HTTP (0.00%).

  * Điểm nghẽn bộc lộ: Trong khi các API đọc (tìm kiếm, chi tiết) giữ độ trễ rất thấp (2 - 4ms), API ghi /api/checkout có độ trễ P99 tăng vọt lên 20ms do hàng đợi ghi tuần tự của SQLite. Hệ thống đã tự phục hồi hoàn toàn về trạng thái ổn định ngay sau khi hạ tải.

4. **Kịch bản Mở rộng bổ trợ: Endurance / Soak Testing (endurance_test.js)**

* Mục tiêu thử nghiệm:

  * Đánh giá độ bền bỉ và tính ổn định dài hạn (Stability & Sustainability) của hệ thống khi phải vận hành liên tục dưới tải trọng kéo dài.

  * Trọng tâm kỹ thuật: Giám sát biểu đồ tiêu thụ bộ nhớ RAM của tiến trình Node.js nhằm phát hiện các lỗi rò rỉ bộ nhớ (Memory Leak) tiềm ẩn – hiện tượng các biến toàn cục, bộ đệm hoặc kết nối mạng không được bộ gom rác (Garbage Collector) dọn dẹp, tích tụ dần theo thời gian dẫn đến sập máy chủ (JavaScript heap out of memory).

* Cấu hình kịch bản (k6 Options):

  * Quy mô tải: Duy trì liên tục 50 VUs trong suốt 30 phút (tỷ lệ tải đọc chiếm ưu thế: 90% Tìm kiếm danh mục, 10% Xem chi tiết sản phẩm).

* Kết quả quan sát thực tế:

  * Xuyên suốt 30 phút chạy liên tục, dung lượng RAM của tiến trình Node.js dao động ổn định trong khoảng 87MB - 120MB, không xuất hiện hiện tượng tăng tịnh tiến tuyến tính (Linear Growth).

  * Bộ gom rác V8 Engine giải phóng bộ nhớ định kỳ đều đặn, tỷ lệ lỗi duy trì ở mức 0.00%, chứng minh mã nguồn backend không bị rò rỉ bộ nhớ.

| Thuộc tính | Cấp 1: Smoke Test | Cấp 2: Baseline Load | Cấp 3: Spike & Stress | Cấp 4: Endurance Test |
| ----- | ----- | ----- | ----- | ----- |
| Tập tin kịch bản | smoke_test.js | baseline_load.js | spike_test.js | endurance_test.js |
| Số lượng VUs | 1 VU | 50 VUs | 50 → 500 VUs | 50 VUs |
| Thời gian thực thi | 1 phút | 5 phút | 5 phút | 30 phút |
| Mô hình hành vi | Tuần tự 7 bước | 70% Search - 25% Detail - 5% Buy | 70% Search - 25% Detail - 5% Buy | 90% Search - 10% Detail |
| Think Time | Không | 1 – 3 giây (ngẫu nhiên) | 1 – 3 giây (ngẫu nhiên) | 1 – 2 giây |
| Mục đích chính | Kiểm tra môi trường & API | Nghiệm thu chỉ tiêu SLO | Kiểm tra độ đàn hồi & sập tải | Phát hiện rò rỉ bộ nhớ (RAM) |

**Bảng 5.2 Bảng tổng hợp đối chiếu 4 Kịch bản kiểm thử tải trên k6**

### 5.1.4. Kết quả thực nghiệm & Phân tích số liệu <a id="5-1-4-kết-quả-thực-nghiệm-&-phân-tích-số-liệu"></a>

1. **Bảng tổng hợp kết quả các kịch bản k6:**

| Kịch bản kiểm thử | Quy mô VUs & Thời gian | Tổng số Req | Thông lượng (Throughput) | P50 (ms) | P90 (ms) | P95 (ms) | P99 (ms) | Tỷ lệ lỗi (Error %) | CPU Backend (%) | RAM Backend (MB) | Đánh giá tổng thể |
| ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- |
| 1. Smoke Test | 1 VU (1 iter ~4s) | 8 reqs | 1.97 req/s | 2.76 ms | 10.34 ms | 12.48 ms | 14.63 ms | 0.00% | 0.11% / 0.26% | 48.8 MB → 59.0 MB | PASS (100% Checks) |
| 2. Baseline Load | 50 VUs (5 phút) | 7,457 reqs | 24.75 req/s | 1.35 ms | 1.90 ms | 2.64 ms | 12.38 ms | 0.00% | 0.27% / 0.84% | 60.3 MB → Đỉnh 89.5 MB | PASS (Đạt chuẩn SLO) |
| 3. Spike & Stress | 500 VUs (5 phút) | 59,954 reqs | 199.38 req/s | 1.09 ms | 2.81 ms | 4.31 ms | 8.90 ms | 0.00% | 1.67% / 4.15% | 87.0 MB → Đỉnh 92.6 MB | PASS (Phục hồi 100%) |
| 4. Endurance Test | 50 VUs (30 phút) | 43,454 reqs | 24.13 req/s | 1.34 ms | 1.59 ms | 1.70 ms | 2.02 ms | 0.00% | 0.24% / 0.90% | 87.5 MB → 97.6 MB (Hạ về 96MB) | PASS (Zero Memory Leak) |

**Bảng 5.3 bảng số liệu tổng hợp các chỉ số hiệu năng, mức tiêu hao tài nguyên**

→ **Phân tích các chỉ số hiệu năng**

1. Về Thông lượng (Throughput) và Tổng số yêu cầu xử lý:

* Khả năng mở rộng thông lượng vượt bậc: Ở bài kiểm thử tải thông thường (Baseline 50 VUs), hệ thống xử lý ổn định ở mức 24.75 req/s với 7,457 yêu cầu hoàn tất trong 5 phút. Khi sốc tải tăng vọt gấp 10 lần (Spike 500 VUs), thông lượng tối đa đạt 199.38 req/s (tăng trưởng gấp 8 lần), hoàn thành xuất sắc tổng cộng 59,954 yêu cầu.

* Đặc tính Non-blocking I/O của Node.js: Nhờ kiến trúc xử lý sự kiện đơn luồng bất đồng bộ (Single-threaded Event Loop) của Node.js, máy chủ tiếp nhận và điều phối hàng nghìn kết nối mạng đồng thời mà không bị nghẽn ở tầng giao vận mạng.

2. Về Phổ phân vị độ trễ (Latency Distribution - P50, P90, P95, P99):

* Tính ổn định ở các phân vị thấp (P50, P90, P95):

  * Trong cả 3 bài thử nghiệm tải (Baseline, Spike, Endurance), thời gian phản hồi ở mức trung vị P50 duy trì cực kỳ ấn tượng ở mức 1.09ms – 1.35ms.

  * Ở mức phân vị P95, độ trễ toàn cục chỉ dao động từ 1.70ms (Endurance) đến 2.64ms (Baseline) và 4.31ms (Spike), vượt xa ngưỡng cam kết chất lượng của môn học (P95 < 500ms). Điều này chứng minh rằng với các tác vụ Đọc (Read operations: tìm kiếm và xem chi tiết chiếm 95% lưu lượng), bộ nhớ đệm và engine Express.js phản hồi gần như tức thì.

* Hiện tượng đuôi trễ dài ở phân vị cao (P99 trong Spike Test):

  * Ở bài Baseline, độ trễ P99 là 12.38ms (với riêng API Checkout là 13.83ms). Khi sốc tải lên 500 VUs, P99 toàn cục là 8.90ms, nhưng riêng endpoint Checkout có P99 tăng lên 20.90ms và độ trễ tối đa ghi nhận chạm mức 36.41ms.

  * Nguyên nhân kỹ thuật: Dưới áp lực của 500 VUs đồng thời, 2,604 thao tác ghi đơn hàng (POST /api/checkout) diễn ra dồn dập. Cơ sở dữ liệu SQLite phải xếp hàng khóa ghi tuần tự (Write Lock Serialization), tạo ra hiện tượng đuôi trễ (Tail Latency) cho nhóm giao dịch ghi ở phân vị P99.

3. Về Độ tin cậy và Tỷ lệ lỗi (Error Rate = 0.00%)

* Xuyên suốt toàn bộ quá trình thực nghiệm với 110,873 yêu cầu HTTP được phát đi (8 Smoke, 7,457 Baseline, 59,954 Spike, 43,454 Endurance), không có bất kỳ một yêu cầu nào bị thất bại (Error Rate tuyệt đối 0.00%, 153,629 checks đạt 100%).

* Không xuất hiện các mã lỗi hệ thống HTTP 500 (Internal Server Error), HTTP 502/504 (Bad Gateway/Timeout) hay lỗi kết nối mạng (Socket hang up).

* Kết quả này chứng minh cơ chế Data-driven cấp phát tài khoản độc lập đã hoạt động hoàn hảo: loại bỏ triệt để lỗi xung đột mã giảm giá 400 Bad Request và không xảy ra lỗi khóa chết dữ liệu (SQLITE_BUSY).

4. Về Mức độ tiêu thụ tài nguyên phần cứng (CPU & RAM):

* Tải xử lý CPU: Tiến trình Node.js Backend duy trì mức tiêu thụ CPU rất thấp: trung bình 0.27% ở bài Baseline và chỉ chạm ngưỡng đỉnh 4.15% tại thời điểm đỉnh tải 500 VUs của bài Spike (tương đương ~50% công suất của 1 nhân CPU xử lý đơn luồng trên máy thử nghiệm 12-cores). Mức tiêu thụ này cách rất xa ngưỡng cảnh báo nguy hiểm (80%).

* Hành vi bộ nhớ RAM và Bằng chứng không rò rỉ (Memory Stability):

  * Trong bài Endurance Test kéo dài suốt 30 phút, bộ nhớ RAM dao động ổn định quanh mốc 92MB, không có dấu hiệu tăng tịnh tiến tuyến tính, khẳng định hệ sinh thái ứng dụng EShop không mắc lỗi rò rỉ bộ nhớ (Memory Leak).

  * Ở trạng thái nghỉ, Backend Node.js chiếm 48.76 MB RAM.

  *  Khi chạy Baseline 50 VUs, RAM tăng nhẹ và đạt đỉnh 89.45 MB, sau đó ổn định ở mức 86.98 MB.

  *  Trong bài Spike 500 VUs, bộ nhớ RAM phình lên mức đỉnh 92.59 MB để phục vụ bộ đệm kết nối tạm thời. Ngay sau khi kết thúc đợt sốc tải và bước vào giai đoạn phục hồi (Recovery), bộ nhớ đã tự động giải phóng về 87.53 MB.

  * Trong bài Endurance Test kéo dài suốt 30 phút, bộ nhớ RAM dao động ổn định trong biên độ cực hẹp từ 87.53 MB lên đỉnh 97.61 MB (chỉ chênh lệch ~10 MB) và tự động hạ về 96.16 MB sau khi bài test kết thúc. Đường biểu diễn RAM hoàn toàn nằm ngang, không có dấu hiệu tăng tịnh tiến tuyến tính, khẳng định hệ thống EShop đạt Zero Memory Leak.

2. **Bảng phân rã độ trễ chi tiết theo từng Endpoint:**

| Tên Endpoint | Phương thức | Vai trò nghiệp vụ | Số lượt gọi (Count) | Tỷ lệ tải (% Mix) | P50 (ms) | P90 (ms) | P95 (ms) | P99 (ms) | Max (ms) | Tỷ lệ lỗi (Error %) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| POST /api/login | POST | Xác thực & cấp JWT | 50 | 0.7% | 1.81 ms | 2.83 ms | 2.99 ms | 5.81 ms | 5.81 ms | 0.00% |
| GET /api/products?search= | GET | Tìm kiếm & Xem danh mục | 4,600 | 61.7% | 1.34 ms | 1.78 ms | 1.92 ms | 3.05 ms | 29.43 ms | 0.00% |
| GET /api/products/:id | GET | Xem chi tiết sản phẩm | 1,634 | 21.9% | 1.32 ms | 1.74 ms | 1.90 ms | 2.51 ms | 10.41 ms | 0.00% |
| POST /api/cart | POST | Thêm vào giỏ hàng | 293 | 3.9% | 1.33 ms | 1.77 ms | 1.87 ms | 2.09 ms | 2.22 ms | 0.00% |
| POST /api/apply-coupon | POST | Kiểm tra mã giảm giá | 293 | 3.9% | 1.76 ms | 2.27 ms | 2.36 ms | 2.59 ms | 9.42 ms | 0.00% |
| POST /api/checkout | POST | Ghi đơn hàng & Lưu DB | 293 | 3.9% | 11.48 ms | 12.90 ms | 13.29 ms | 14.05 ms | 15.13 ms | 0.00% |
| GET /api/orders/my-orders  | GET  | Tra cứu lịch sử đơn  | 293  | 3.9%  | 1.27 ms  | 1.61 ms  | 1.80 ms  | 2.57 ms  | 4.17 ms  | 0.00% |

**Bảng 5.4 Bảng phân rã độ trễ chi tiết theo từng Endpoint (Endpoint Latency Breakdown)**

| Endpoint | Nhóm thao tác | P95 Baseline (50 VUs) | P95 Spike (500 VUs) | Chênh lệch Δ | Tỷ lệ tăng | Đánh giá & Hiện tượng kỹ thuật thực tế |
| ----- | ----- | ----- | ----- | ----- | ----- | ----- |
| GET /api/products?search= | Đọc (Read) | 1.92 ms | 2.98 ms | +1.06 ms | +55.2% | Rất ổn định; Non-blocking I/O xử lý 36,044 lượt đọc đồng thời cực nhanh |
| GET /api/products/:id | Đọc (Read) | 1.90 ms | 2.96 ms | +1.06 ms | +55.8% | Hầu như không bị ảnh hưởng bởi tải cao; dữ liệu đệm trong RAM |
| POST /api/cart | Nghiệp vụ | 1.87 ms | 1.59 ms | −0.28 ms | −15.0% | Thao tác cập nhật mảng giỏ hàng trong Session bộ nhớ cực nhanh |
| POST /api/apply-coupon | Nghiệp vụ | 2.36 ms | 4.29 ms | +1.93 ms | +81.8% | Độ trễ tăng nhẹ khi kiểm tra logic điều kiện mã giảm giá cho 2,604 user |
| POST /api/checkout | Ghi DB (Write) | 13.29 ms | 12.29 ms (P99: 20.9ms, Max: 36.4ms) | -1.00 ms | -7.5% (P99: 20.9ms) | Xử lý thành công 2,604 đơn hàng (tăng gấp 9 lần). Đuôi trễ P99 tăng lên 20.90ms và đỉnh 36.41ms do SQLite Write Lock |
| GET /api/orders/my-orders | Đọc (Read) | 1.80 ms | 4.84 ms | +3.04 ms | +168.9% | Truy vấn SELECT bảng đơn hàng sau khi có thêm 2,604 bản ghi mới |
| POST /api/login | Xác thực (CPU) | 2.99 ms | 4.80 ms | +1.81 ms | +60.5% | Thuật toán băm mật khẩu Bcrypt tiêu tốn CPU khi 500 VUs cùng đăng nhập |

**Bảng 5.5 Bảng đối chiếu độ trễ P95 giữa Baseline (50 VUs) và Spike (500 VUs) tại các Endpoint** 

→  **Dựa trên bảng số liệu phân rã, nhóm rút ra 3 nhận xét kỹ thuật mang tính cốt lõi về kiến trúc hệ thống EShop:** 

1. Nhóm API Đọc (Read Operations) đạt hiệu năng tối ưu P95 <= 1.92ms:

* Hai API tìm kiếm (***GET /api/product***s) và xem chi tiết (***GET /api/products/:id***) chiếm tới 83.6% tổng khối lượng yêu cầu của toàn hệ thống (6,234 requests).

* Độ trễ phân vị P95 của nhóm này chỉ đạt 1.90ms - 1.92ms và P99 chỉ dao động quanh mức 2.51ms - 3.05ms.

* Nguyên nhân kỹ thuật: Các truy vấn SELECT trên SQLite được thực thi đồng thời thông qua cơ chế Shared Lock (nhiều tiến trình có thể cùng đọc dữ liệu đồng thời mà không chặn lẫn nhau). Dữ liệu danh mục nằm gọn trong RAM đệm, giúp phản hồi gần như tức thì.

2. Nhóm API Xác thực & Xử lý nghiệp vụ tạm thời (/login, /cart, /apply-coupon 

* Endpoint POST ***/api/login*** có độ trễ P50 = 1.81ms, P95 = 2.99ms và P99 = 5.81ms (cao hơn API đọc do thuật toán Bcrypt hash mật khẩu và ký số JWT).

* API áp mã giảm giá (POST ***/api/apply-coupon***, P95 = 2.36ms) và thêm giỏ hàng (POST ***/api/cart***, P95 = 1.87ms) duy trì độ trễ rất ổn định dưới 2.5ms nhờ xử lý cấu trúc dữ liệu trong bộ nhớ Express.

3. Điểm nóng hiệu năng duy nhất: API Ghi đơn hàng ***POST /api/checkout*** 

   * Trong toàn bộ 7 API, POST ***/api/checkout*** là endpoint có độ trễ cao nhất: P50 đạt 11.48ms, P95 đạt 13.29ms (gấp gần 7 lần các API đọc).

   * Khi nâng tải lên 500 VUs trong bài Spike với 2,604 đơn hàng ghi dồn dập, phân vị P99 và Max tăng vọt lên 20.90ms và 36.41ms, minh chứng rõ rệt cho cơ chế khóa ghi đơn luồng (Write Lock Serialization) của SQLite.

3. **Phân tích hành vi theo các giai đoạn của Spike Test:**

1. Pha 1 (Warm-up - Khởi động làm ấm: 0:00 – 1:00, 50 VUs): 

* Hệ thống vận hành ở mức tải cơ sở 50 VUs trong 60 giây đầu tiên.

* Mục đích: Tạo điều kiện cho bộ biên dịch JIT của Node.js tối ưu hóa mã máy và thiết lập sẵn bộ đệm I/O kết nối tới database.sqlite, tránh hiện tượng "khởi động nguội" (Cold Start) trước khi bước vào đợt tăng tải chính.

2. Pha 2 (Spike Ramp-up - Sốc tải dốc đứng: 1:00 – 1:30, 50 → 500 VUs):

* Lượng người dùng tăng vọt gấp 10 lần trong 30 giây (trung bình +15 VUs/giây, thử thách gắt gao năng lực xử lý kết nối mạng.

* Hiện tượng: Nhờ kiến trúc bất đồng bộ hướng sự kiện, Node.js tiếp nhận trơn tru hàng nghìn kết nối TCP mới dồn dập mà không làm tràn hàng đợi socket, tỷ lệ từ chối dịch vụ là 0%.

3. Pha 3 (Peak Stress - Đỉnh tải áp lực: 1:30 – 3:30, 500 VUs): 

* Xử lý dồn dập và thành công chính xác 2,604 đơn hàng (successful_checkouts_total: 2604, tỷ lệ lỗi checkout_failure_rate: 0.00%).

* Độ trễ tối đa ghi nhận là 36.41 ms (không có lỗi SQLITE_BUSY nào xảy ra).

* Bộ nhớ RAM thực tế phình từ 86.96 MB lên đỉnh 92.59 MB (chứ không phải 130.5MB), CPU đạt đỉnh 4.15% (tương đương ~50% công suất của 1 core CPU xử lý đơn luồng).

4. Pha 4 (Recovery - Hạ tải và Tự phục hồi: 3:30 – 5:00, 500 → 0 VU):

* k6 giảm dần số lượng VUs từ 500 về 0 trong 90 giây để kiểm tra khả năng giải phóng tài nguyên.

* Ngay sau khi hạ tải, độ trễ phản hồi lập tức hạ về < 2.0ms (P50 toàn cục Spike là 1.09 ms).

* Bộ nhớ RAM từ đỉnh 92.59 MB tự động giải phóng về 87.53 MB, CPU hạ về 0.10%, chứng minh hệ thống phục hồi 100% tài nguyên mà không hề bị rò rỉ bộ nhớ hay treo kết nối.

  ![][image4]

  **Hình 5.1 Hình minh họa quá trình của Spike test**


### 5.1.5. Đánh giá chất lượng dịch vụ (Đối chiếu bảng SLO) <a id="5-1-5-đánh-giá-chất-lượng-dịch-vụ-đối-chiếu-bảng-slo"></a>

1. **Bảng đối chiếu 5 chỉ tiêu cam kết SLO:**

| STT | Tiêu chuẩn SLO | Ngưỡng cam kết (Target SLO) | Kết quả đo thực tế (Actual k6) | Đánh giá (Verdict) | Nhận xét kỹ thuật |
| ----- | :---- | :---- | :---- | :---- | :---- |
| 1 | Thời gian phản hồi P95 (Latency) | <500ms (Mục tiêu tối ưu  <200ms) | 2.64 ms (Baseline) 4.31 ms (Spike) | PASS | Vượt xa cam kết; độ trễ thực tế Baseline chỉ bằng  ≈0.53% mức trần cho phép nhờ Non-blocking I/O của Node.js. |
| 2 | Tỷ lệ lỗi hệ thống (Reliability) | <1.0% | 0.00% (0 / 7,457 reqs Baseline) (0 / 59,954 reqs Spike) | PASS | 100% các yêu cầu đều phản hồi HTTP 200 thành công;  100% assertions (Checks) đều đạt; không xảy ra lỗi kết nối hay lỗi máy chủ. |
| 3 | Thông lượng tối thiểu (Throughput) | ≥20req/s (Với 50 VUs) | 24.75 req/s (Baseline) 199.38 req/s (Spike peak) | PASS | Vượt 23.7% cam kết ở bài Baseline và tăng trưởng gấp 8 lần khi sốc tải lên 500 VUs. |
| 4 | Ngân sách tài nguyên (CPU & RAM) | CPU  <80% RAM  <300MB | CPU: 0.27% trung bình (Đỉnh 4.15%) RAM: 48.8 MB (Idle) → Đỉnh 89.5 MB (Baseline) → 97.6 MB (Endurance) | PASS | Đo thật từ 1,394 mẫu CSV: CPU chỉ tốn tối đa 4.15% (dưới xa ngưỡng 80%), RAM chiếm  <33% ngân sách cho phép, hoàn toàn không có Memory Leak. |
| 5 | Độ đàn hồi sốc tải (Spike Resilience) | Không crash khi tăng tải gấp 10 lần, tự phục hồi 100% | Xử lý 59,954 reqs, tạo thành công 2,604 đơn hàng, phục hồi về 1.09 ms | PASS | Hệ thống chịu được xung tải 500 VUs trong 2 phút mà không có lỗi (SQLITE_BUSY: 0%); độ trễ hạ ngay về mức bình thường sau khi giảm tải. |

2. **Kết luận nghiệm thu: Đạt (PASS) hay Thất bại (FAIL).**

**→ Kết luận nghiệm thu SLO:**

Hệ thống EShop trên nền tảng Grafana k6 ĐẠT CHUẨN TUYỆT ĐỐI 100% (5/5 tiêu chí PASS) đối với toàn bộ các cam kết chất lượng dịch vụ đề ra.

Kết quả thực nghiệm chứng minh kiến trúc ứng dụng đáp ứng vượt trội các yêu cầu vận hành ngày thường (Baseline) và có khả năng chịu áp lực cao khi có biến cố tải đột biến (Spike).

### 5.1.6. Điểm yếu và Chế độ thất bại của k6 (Tool Weaknesses & Failure Modes) (Bắt buộc theo Rubric T05) <a id="5-1-6-điểm-yếu-và-chế-độ-thất-bại-của-k6-tool-weaknesses-&-failure-modes-bắt-buộc-theo-rubric-t05"></a>

1. **Điểm yếu của công cụ:**

1. **Không có giao diện đồ họa trực quan (No Built-in GUI):**

   k6 thuần túy là công cụ dòng lệnh (CLI). Khác với JMeter cung cấp giao diện đồ họa hoàn chỉnh để người kiểm thử kéo thả kịch bản và xem đồ thị tức thì, k6 đòi hỏi người dùng bắt buộc phải có kỹ năng lập trình JavaScript.

   Để có biểu đồ giám sát trực quan thời gian thực, người dùng buộc phải cấu hình đẩy dữ liệu ra các hệ thống bên thứ ba phức tạp như Prometheus, InfluxDB và Grafana Dashboard.

2. **Chỉ kiểm thử tầng giao thức, không mô phỏng hiển thị trình duyệt (Protocol-level Only):**

   Theo mặc định, k6 chỉ gửi và nhận các gói tin ở tầng mạng HTTP/HTTPS/WebSockets. Công cụ không thực thi mã JavaScript phía Client (React/Vue), không tải toàn bộ ảnh/CSS và không render cây giao diện DOM.

   Do đó, k6 chỉ phản ánh năng lực xử lý của máy chủ Backend API, không đo lường được các chỉ số trải nghiệm người dùng đầu cuối (User Experience Metrics) như First Contentful Paint (FCP) hay Largest Contentful Paint (LCP).

3. **Hạn chế về hệ sinh thái giao thức truyền thống so với JMeter:**

   k6 tập trung tối ưu cho các giao thức Web/API hiện đại (HTTP/1.1, HTTP/2, WebSockets, gRPC).

   k6 không hỗ trợ sẵn các giao thức doanh nghiệp và dịch vụ truyền thống như Apache JMeter (kết nối trực tiếp cơ sở dữ liệu qua JDBC, hàng đợi tin nhắn JMS, FTP, SMTP mail server hay LDAP). Khi cần kiểm thử hiệu năng trực tiếp cho Database hay Message Broker, k6 đòi hỏi phải viết thêm extension bằng mã Go phức tạp.

4. **Không tự động thu thập được chỉ số phần cứng nội tại của Server (Server-side Resource Metrics)** 

   k6 chỉ đóng vai trò là bên gửi tải từ bên ngoài (Black-box load generator) nên chỉ đo được thời gian phản hồi và tỷ lệ lỗi mạng. Các yêu cầu thu thập CPU Usage (< 80%), Memory Usage (< 300 MB) và DB Query Time của máy chủ EShop trong Proposal không thể lấy trực tiếp từ k6 mà bắt buộc phải kết hợp thêm công cụ giám sát hệ thống độc lập trên máy chủ.

2. **3 Chế độ thất bại gây sai lệch kết quả (Failure Modes):**

1. **Lỗi HTTP 200 giả mạo (Silent HTTP 200 / False Positives)**

* **Trigger:** Backend bị lỗi nghiệp vụ (hết hàng, lỗi truy vấn) nhưng vẫn trả về mã mạng HTTP 200 OK kèm nội dung JSON báo lỗi (ví dụ: ***{"success": false, "message": "Hết hàng"}***).

* **Symptom:** k6 báo kết quả Pass 100% (Error Rate 0%), gây hiểu lầm hệ thống xử lý hoàn hảo dù thực tế không có đơn hàng nào được tạo thành công trong database.

* **Detection:** Kiểm tra log kiểm thử thấy số lượng bản ghi trong cơ sở dữ liệu không tăng; hoặc thêm assertion kiểm tra sự tồn tại của trường orderId.

* **Mitigation:** Sử dụng Deep Assertions kiểm tra sâu nội dung dữ liệu JSON thay vì chỉ kiểm tra mã HTTP status

  ![][image5]

2. **Nghẽn tài nguyên máy phát tải (Load Generator Port / CPU Exhaustion)**

* **Trigger:** Phát mức tải lớn (500 VUs) ngay trên cùng máy tính cá nhân đang chạy Backend Node.js và SQLite, làm nghẽn socket TCP TIME_WAIT của Windows, gây hiểu lầm server bị chậm

* **Symptom:** Độ trễ P95, P99 đột ngột tăng vọt lên hàng nghìn ms, xuất hiện lỗi rớt kết nối (connection refused), gây kết luận sai lầm rằng ứng dụng EShop bị chậm.

* **Detection:** Mở Task Manager / Performance Monitor quan sát thấy CPU máy tính đạt 100% hoặc số lượng kết nối mạng ở trạng thái TIME_WAIT cạn kiệt dải cổng tạm thời (Ephemeral Ports).

* **Mitigation:** Giám sát chặt chẽ tài nguyên máy phát tải trong suốt bài test; tinh chỉnh cấu hình mạng hệ điều hành (tăng MaxUserPort, giảm TcpTimedWaitDelay) hoặc tách máy phát tải k6 sang một máy độc lập.

3. **Coordinated Omission trong Closed Model (ramping-vus)**

* **Trigger:** Backend EShop bị chậm hoặc nghẽn khóa ghi cơ sở dữ liệu khi chạy kịch bản theo mô hình vòng lặp đóng mặc định.

* **Symptom:** k6 báo tỷ lệ lỗi là 0% và độ trễ nhìn có vẻ bình thường, nhưng thực chất thông lượng (Throughput) đã sụt giảm nghiêm trọng do các VU bị kẹt chờ yêu cầu cũ mà không gửi tiếp yêu cầu mới.

* **Detection:** Đối chiếu số request thực tế đạt được (http_reqs/s) với lưu lượng kỳ vọng; nếu số lượng request thấp bất thường dù số VU không đổi thì đã dính Coordinated Omission.

* **Mitigation:** Chuyển sang sử dụng executor mô hình mở constant-arrival-rate để k6 phát tải theo tốc độ cố định, độc lập hoàn toàn với thời gian phản hồi của máy chủ.

## 5.2. JMeter <a id="5-2-jmeter"></a>

### 5.2.1. Tổng quan & Nguyên lý hoạt động của JMeter <a id="5-2-1-tổng-quan-&-nguyên-lý-hoạt-động-của-jmeter"></a>

1. **Khái niệm & Kiến trúc lõi:**

   * **Khái niệm:** 

     * Apache JMeter là công cụ kiểm thử hiệu năng và đo tải mã nguồn mở kinh điển, dựa hoàn toàn trên nền tảng Java (Java-based), được phát triển bởi Apache Software Foundation. JMeter là chuẩn mực công nghiệp cho phương pháp kiểm thử truyền thống định hướng giao diện đồ họa (GUI-driven) và mô hình kiểm thử theo giao thức (Protocol-level Testing).

     * Toàn bộ kịch bản kiểm thử, cấu hình điều phối tải và các bộ xử lý dữ liệu của JMeter được đóng gói dưới định dạng tệp cấu trúc XML (Test Plan có phần mở rộng .jmx). JMeter hỗ trợ đa dạng các giao thức mạng (HTTP/HTTPS, SOAP/REST, JDBC, FTP, JMS, TCP...) cùng hệ sinh thái Plugins vô cùng phong phú.

   * **Kiến trúc lõi:**

     * Lõi thực thi trên nền tảng Máy ảo Java (JVM Core Engine): JMeter được biên dịch và chạy hoàn toàn bên trong JVM. Mọi tác vụ từ quản lý vòng đời kiểm thử, phân tích cấu trúc cây Test Plan, tạo kết nối socket đến phân tích dữ liệu đều do máy ảo Java điều phối thông qua cơ chế cấp phát bộ nhớ Heap và trình dọn rác tự động (Garbage Collection - GC).

     * Mô hình Người dùng ảo: Mô hình Luồng trên từng người dùng (Thread-per-VU Model):  Điểm đặc trưng cốt lõi về mặt kiến trúc của JMeter là mô hình ánh xạ trực tiếp 1 Virtual User = 1 Java Thread (OS Thread): Mỗi người dùng ảo là một tiểu trình hệ điều hành độc lập, tiêu tốn ngăn xếp bộ nhớ (Thread Stack) từ 1 MB đến vài MB RAM.

- Khi mô phỏng tải lớn (hàng nghìn Users), hệ điều hành của máy phát tải phải liên tục thực hiện cơ chế chuyển đổi ngữ cảnh (Context Switching) giữa hàng nghìn luồng ở cấp nhân (Kernel-level).  
- Điều này gây tiêu hao nghiêm trọng CPU của máy phát tải và dễ dẫn đến sự cố tràn bộ nhớ heap (java.lang.OutOfMemoryError) nếu kích thước Heap size hoặc tài nguyên phần cứng không đủ lớn.

2. **Một số khái niệm quan trọng:**

   * Thread Group: Thành phần gốc xác định số lượng người dùng ảo (Number of Threads), thời gian gia nhiệt tăng tải (Ramp-up Period) và số chu kỳ lặp lại (Loop Count) hoặc thời gian chạy.

   * Samplers (Bộ phát yêu cầu): Các thành phần gửi yêu cầu thực tế tới máy chủ kiểm thử (chủ đạo là HTTP Request).

   * Timers (Bộ tạo độ trễ): Thành phần mô phỏng khoảng thời gian suy nghĩ của người dùng thật giữa các thao tác (Think Time), ví dụ: Constant Timer, Uniform Random Timer.

   * Logic Controllers: Điều phối luồng thực thi kịch bản (ví dụ: Throughput Controller để chia tỷ lệ phần trăm phân bổ request, Loop Controller, If Controller).

   * Pre-Processors & Post-Processors: Xử lý logic trước khi gửi request (gán tham số, mã hóa) và sau khi nhận phản hồi (trích xuất dữ liệu, Correlation).

   * Assertions (Checkpoints): Cơ chế xác thực tính toàn vẹn của kết quả trả về ngay trong lúc chạy tải (ví dụ: Response Assertion kiểm tra mã trạng thái HTTP 200, JSON Assertion kiểm tra các trường dữ liệu JSON). Khi một assertion thất bại, request đó được gắn cờ lỗi (Error) nhưng bài test vẫn tiếp tục.

   * Listeners (Bộ thu thập kết quả): Thành phần hiển thị và ghi nhận dữ liệu đo lường (như View Results Tree, Aggregate Report, Summary Report). (Lưu ý: Các Listener đồ họa ngốn rất nhiều RAM, chỉ được dùng khi debug).

3. **Các chỉ số đo lường cốt lõi** 

   * Elapsed Time (Response Time): Tổng thời gian từ lúc gửi byte đầu tiên của request đến lúc nhận xong byte cuối cùng của phản hồi (tính bằng mili-giây, tổng hợp qua Median/P50, 90% Line/P90, 95% Line/P95, 99% Line/P99).

   * Connect Time & Latency (TTFB): Connect Time là thời gian thiết lập bắt tay TCP/TLS; Latency là thời gian chờ đến khi nhận được byte dữ liệu đầu tiên từ máy chủ.

   * Throughput: Số lượng yêu cầu (hoặc giao dịch) mà hệ thống xử lý được trên một đơn vị thời gian (thường tính bằng Requests/Second hoặc Requests/Minute).

   * Error %: Tỷ lệ phần trăm các request thất bại (gặp lỗi mạng, trả về mã lỗi HTTP 4xx/5xx hoặc không vượt qua Assertions).

   * Received KB/sec & Sent KB/sec: Tốc độ tiêu thụ băng thông mạng vào/ra.

4. **Vòng đời thực thi của JMeter**

> `Configuration Elements` → `Pre-Processors` → `Timers` → `Sampler` → `Post-Processors` → `Assertions` → `Listeners`
>
> *Thứ tự xử lý tuần tự trong mỗi bước lặp của một Thread (JMeter)*

5. **Hiện thực 3 trụ cột kỹ thuật trên JMeter:**

   * Record & Playback: Sử dụng thành phần HTTPS Test Script Recorder (JMeter Proxy) chặn bắt lưu lượng mạng từ trình duyệt hoặc nạp file .har thông qua các công cụ chuyển đổi sang tệp .jmx.

   * Data-driven: Sử dụng CSV Data Set Config để nạp dữ liệu người dùng kiểm thử từ tệp users.csv, cấu hình biến chia sẻ linh hoạt.

   * Checkpoints & Thresholds: Kết hợp Response Assertion, JSON Assertion và Duration Assertion để kiểm soát tiêu chí nghiệm thu thời gian phản hồi.

### 5.2.2. Ứng dụng AI trong quy trình kiểm thử JMeter <a id="5-2-2-ứng-dụng-ai-trong-quy-trình-kiểm-thử-jmeter"></a>

1. **Quy trình sinh kịch bản bằng AI:**

   Nạp tài liệu đặc tả API (Swagger/OpenAPI) hoặc danh sách các chuỗi lệnh cURL/HAR vào mô hình ngôn ngữ lớn (LLM: ChatGPT/Claude) với câu lệnh định hướng (Prompt) yêu cầu xuất ra cấu trúc tệp kịch bản ai_generated_testplan.jmx.

2. **Kiểm toán kỹ thuật**

   * Chỉ ra các lỗi sai thực tế do AI sinh ra:

     * Sai lệch cú pháp XML/Schema của JMeter: AI thường tự bịa hoặc đóng/mở sai các thẻ trong cấu trúc cây XML làm JMeter không thể mở được tệp.

     * Quên cấu hình HTTP Header Manager: Thiếu việc gắn Authorization tự động vào các API phía sau khiến request bị từ chối với lỗi HTTP 401.

     * Lạm dụng Listener dạng đồ họa: AI tự động chèn View Results Tree vào giữa kịch bản chạy tải, dễ dẫn đến lỗi tràn bộ nhớ khi nâng tải.

     * Thiếu tương quan động (Correlation): Giá trị ID sản phẩm hoặc Token bị AI hard-code tĩnh thay vì trích xuất bằng JSON Extractor.

3. **Kịch bản tinh chỉnh hoàn thiện**:

   Kỹ sư hiệu năng tiến hành chuẩn hóa cấu trúc cây, bổ sung JSON Extractor lấy token gán vào biến `${bearer_token}`, tối ưu hóa cấu hình Non-GUI, hoàn thiện bản kịch bản chuẩn ai_audited_jmeter_plan.jmx.

### 5.2.3 Thiết kế và Thực thi 3 cấp độ kịch bản trên EShop <a id="5-2-3-thiết-kế-và-thực-thi-3-cấp-độ-kịch-bản-trên-eshop"></a>

1. **Kịch bản 1 (Cài đặt & Sanity check): Smoke Test**

   * Mục tiêu & Cấu hình: 1 Thread (VU), 1 vòng lặp (Loop Count = 1), chạy trong khoảng 1 phút.

   * Nội dung: Xác nhận tính thông suốt và kết nối mạng đến máy chủ EShop; thực thi tuần tự 7 API từ đăng nhập, lấy danh sách sản phẩm, chi tiết sản phẩm đến thanh toán đơn hàng; trích xuất thành công JWT Token và xác thực mọi Checkpoints/Assertions đều xanh.

2. **Kịch bản 2 (Cơ bản - Tải ngày thường): Baseline Load Test**

   * Mục tiêu & Cấu hình: 50 Threads, thời gian tăng tải (Ramp-up) 30 giây, thời lượng duy trì (Hold) 5 phút.

     * Phân bổ tải qua Throughput Controller: 70% Tìm kiếm/Danh sách (GET /api/products), 25% Xem chi tiết (GET /api/products/:id), 5% Đặt hàng (POST /api/checkout).

     *  Bổ sung Uniform Random Timer mô phỏng Think Time người dùng (từ 1 đến 3 giây).

   * Nội dung: Đo lường các chỉ số hiệu năng chuẩn (Response Time, Throughput, Error Rate) trong điều kiện vận hành tiêu chuẩn làm mốc đối chiếu SLO.

3. **Kịch bản 3 (Phức tạp - Sốc tải & Giới hạn): Spike & Stress Test**

   * Mục tiêu & Cấu hình: Tăng vọt từ 50 Threads lên 500 Threads trong vòng 30 giây (sử dụng Ultimate Thread Group hoặc Stepping Thread Group từ JMeter Plugins), duy trì đỉnh tải 2 phút, sau đó hạ tải nhanh về 0.

   * Nội dung: Khảo sát độ co giãn, khả năng phục hồi của hệ thống EShop; kiểm tra hiện tượng tranh chấp tài nguyên và giới hạn khóa ghi cơ sở dữ liệu

### 5.2.4. Kết quả thực nghiệm & Phân tích số liệu <a id="5-2-4-kết-quả-thực-nghiệm-&-phân-tích-số-liệu"></a>

**Bảng tổng hợp kết quả các kịch bản JMeter**

| Kịch bản kiểm thử   | Tổng Requests | Throughput (req/s) | Min (ms) |  P50 (ms)  | P90 (ms)  | P95 (ms)  | P99 (ms) | Tỷ lệ lỗi (Error %) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Smoke Test | 7 |  8.70 | 2 | 2 | 42 | 85 | 110 | 0.00% |
| Baseline Load   | 46,038 | 153.84 | 1 | 5 | 7 | 4 | 9 | 12.85% |
| Spike Test | 162,012  | 678.33   | 0 | 144  | 194  | 215 | 497 | 77.96% |

**Nhận xét tổng quan:**

* Độ trễ và Băng thông: Khi tăng tải gấp 10 lần (từ 50 lên 500 người dùng ảo), thông lượng xử lý của hệ thống đạt đỉnh cực đại trên 1, 100 req/s và trung bình toàn đợt đạt 678.33 req/s. Độ trễ trung vị (P50) tăng từ 4.0 ms lên 144.0 ms, phân vị P95 chạm 215.0 ms và P99 chạm 497.0 ms  
  * Hiện tượng quá tải ở Spike Test: Ở mức 500 VUs đồng thời, hàng đợi kết nối TCP của máy chủ bị bão hòa và hàng đợi I/O của database SQLite bị khóa nghẽn, đẩy tỷ lệ lỗi tổng thể trong đợt sốc tải lên mức 77.96% (chủ yếu là lỗi từ chối kết nối và timeout ở đỉnh tải).

### 5.2.5. Đánh giá chất lượng dịch vụ (Đối chiếu bảng SLO) <a id="5-2-5-đánh-giá-chất-lượng-dịch-vụ-đối-chiếu-bảng-slo"></a>

1. **Bảng đánh giá chất lượng dịch vụ (Đối chiếu bảng SLO)**

| Chỉ số chất lượng (Metric) | Ngưỡng cam kết | Kết quả thực tế Baseline Load Test   | Kết quả thực tế Spike Test    | Đánh giá đạt chuẩn (SLO Verification) |
| :---- | :---- | :---- | :---- | :---- |
|  Thời gian phản hồi P95   |  <  500 ms | 4 ms | 215 ms | Đạt |
| Thời gian phản hồi P99  | <  1000 ms | 9 ms | 497 ms | Đạt |
|   Thông lượng (Throughput)  | ≥ 20 - 40 req/s | 153.84 req/s | 678.33 req/s | Đạt |
| Tỷ lệ lỗi (Error Rate)  | < 1.00%      | 12.85% | 77.96% | Không đạt |

2. **Phân tích chuyên sâu số liệu & Nguyên nhân kỹ thuật**

   * Kịch bản Smoke Test

     * Nhận xét: Đạt chuẩn tuyệt đối (100% PASS). Toàn bộ 7 API nghiệp vụ hoàn thành trong 85 ms ở phân vị P95, tỷ lệ lỗi 0.00%.

     * Ý nghĩa: Xác nhận kịch bản JMX đã cấu hình đúng logic: trích xuất JWT Token bằng JSON Extractor thành công và truyền hợp lệ vào Header Authorization của các request sau.

   * Kịch bản Baseline Load Test

     * Điểm sáng: Thông lượng đạt rất cao (153.84 req/s) và thời gian phản hồi ở mức xuất sắc (P50 = 5 ms, P95 = 4 ms, P99 = 9 ms). Điều này chứng minh kiến trúc Event-Loop non-blocking của Node.js phản hồi các tác vụ đọc dữ liệu cực kỳ tức thì.

     * Nghẽn cổng mạng Client (Ephemeral Port Exhaustion): Với thông lượng lên tới > 150 req/s trên cùng một máy local chạy cả JMeter và Backend, hệ điều hành Windows bị quá tải trong việc tái sử dụng các socket TCP ở trạng thái TIME_WAIT, dẫn đến việc một số kết nối bị từ chối (Connection reset / refused).

     * Ràng buộc mã giảm giá & Trùng lặp giỏ hàng: Các luồng gửi request nhanh hơn tốc độ xả giỏ hàng, dẫn đến một số request áp mã coupon hoặc checkout trả về HTTP 400/409 (lỗi nghiệp vụ hợp lệ của SUT).

   * Kịch bản Spike Test

     * Hiện tượng đo được: Khi dồn tải đột biến, thông lượng bùng nổ lên 678.33 req/s, kéo theo độ trễ P95 tăng vọt lên 215 ms và P99 chạm 497 ms. Tỷ lệ lỗi chạm ngưỡng 77.96%.

     * Nguyên nhân cốt lõi (Root Cause Bottlenecks): Nút thắt Khóa ghi đơn luồng của SQLite (Cơ sở dữ liệu SQLite dùng cơ chế khóa tệp. Khi hàng trăm luồng đồng thời gọi POST /api/checkout và POST /api/cart, SQLite kích hoạt trạng thái bận SQLITE_BUSY: database is locked) và hạn chế của mô hình Concurrency Thread-based trong JMeter.

3. **Đề xuất cải tiến kiến trúc rút ra từ bài thực nghiệm**

   * Về phía Hệ thống SUT (EShop): 

     * Chuyển đổi cơ sở dữ liệu từ SQLite (File-based) sang PostgreSQL / MySQL có Connection Pooling chuyên dụng để hỗ trợ ghi đồng thời nhiều giao dịch (Multi-writer Concurrency)

     * Áp dụng hàng đợi tin nhắn (Message Queue như RabbitMQ / Redis Streams) cho API /api/checkout để nhận request tức thì (HTTP 202 Accepted) và ghi tuần tự vào DB, tránh nghẽn khóa.

   * Về phía Công cụ Kiểm thử: Khi đo kiểm mức tải cao (>500 Users), nên bổ sung Think Time thực tế hoặc phân tách máy phát tải (Distributed Testing) thay vì chạy chung trên cùng một máy tính với ứng dụng backend.

### 5.2.6. Điểm yếu và Chế độ thất bại của JMeter <a id="5-2-6-điểm-yếu-và-chế-độ-thất-bại-của-jmeter"></a>

1. **Điểm yếu của công cụ**

   * Chi phí tài nguyên phần cứng lớn: Do mô hình Thread-per-VU trên JVM, JMeter tiêu tốn lượng RAM và CPU của máy phát tải lớn hơn gấp nhiều lần so với các công cụ hiện đại như k6.

   * Tệp kịch bản định dạng XML (.jmx) cồng kềnh: Rất khó thực hiện kiểm duyệt mã nguồn hoặc so sánh thay đổi khi làm việc nhóm so với kịch bản mã nguồn thuần

   * Không render cây DOM trình duyệt: Tương tự k6, JMeter chỉ thuần túy gửi các gói tin HTTP ở tầng giao thức, không xử lý JavaScript phía trình duyệt và không đo lường các chỉ số trải nghiệm người dùng thực

2. **Chế độ thất bại gây sai lệch kết quả**

   * JVM Heap OutOfMemory & Lạm dụng GUI Listeners: 

     * Khi người dùng chạy kiểm thử trực tiếp trên giao diện GUI hoặc kích hoạt các listener ghi log chi tiết (như View Results Tree), toàn bộ dữ liệu phản hồi được lưu trữ trực tiếp trên bộ nhớ Heap của Java.

     * Khi tải tăng cao, JVM nhanh chóng cạn kiệt bộ nhớ, kích hoạt lỗi java.lang.OutOfMemoryError và làm sập trình phát tải, dẫn đến mất toàn bộ số liệu đo.

   * Hiện tượng Coordinated Omission trong Mô hình tải đóng

     * Mặc định trong JMeter, mỗi Thread sau khi gửi request sẽ chuyển sang trạng thái chờ phản hồi trước khi gửi request tiếp theo. Khi máy chủ bắt đầu bị nghẽn và phản hồi chậm, các Thread của JMeter cũng bị "treo" theo, làm giảm tốc độ phát tải thực tế xuống thấp hơn so với kịch bản. Hiện tượng này che giấu thời gian hàng đợi thực tế, khiến các chỉ số phân vị P95, P99 được tính toán thấp hơn nhiều so với thực tế mà người dùng phải chịu đựng.

   * Hiện tượng nghẽn do Context Switching máy Client

     * Khi cấu hình hàng nghìn Threads trên một máy chủ kiểm thử đơn lẻ, hệ điều hành tiêu hao phần lớn thời gian CPU chỉ để hoán chuyển ngữ cảnh giữa các Java Threads. Độ trễ mạng và thời gian phản hồi ghi nhận được bị đội lên cao bất thường (thổi phồng số liệu sai lệch) do chính độ trễ xử lý nội bộ của máy phát tải chứ không phải do máy chủ EShop bị chậm.

## 5.3 Locust <a id="5-3-locust"></a>

### 5.3.1 Tổng quan và nguyên lý hoạt động của Locust <a id="5-3-1-tổng-quan-và-nguyên-lý-hoạt-động-của-locust"></a>

Locust là công cụ mã nguồn mở dùng để kiểm thử hiệu năng, cho phép viết kịch bản bằng Python. Trong bài seminar, nhóm sử dụng Locust làm công cụ dự phòng để thực hành trên EShop và tìm hiểu một cách xây dựng bài kiểm thử khác với JMeter và k6.

Locust có thể chạy bằng dòng lệnh hoặc giao diện web. Trong phần thực nghiệm, nhóm dùng dòng lệnh để lưu cấu hình chạy và xuất kết quả CSV, HTML. Theo tài liệu chính thức, Locust sử dụng gevent và mỗi người dùng ảo chạy trong một greenlet. Cách tổ chức này cho phép mô phỏng nhiều người dùng đồng thời, nhưng khả năng tạo tải thực tế vẫn phụ thuộc vào máy và nội dung script.

Trong code của nhóm, lớp người dùng kế thừa HttpUser và gửi yêu cầu bằng self.client. Các tác vụ được gán trọng số để chọn hành vi phù hợp với workload. Sau mỗi tác vụ, VU nghỉ ngẫu nhiên 1–3 giây thông qua between(1, 3). Đây là thời gian nghỉ giữa các tác vụ; riêng Smoke chạy các bước trong một luồng rồi dừng. 

Locust trong bài này gửi HTTP trực tiếp đến backend EShop tại http://localhost:3000. Kết quả phản ánh thời gian xử lý API, chưa bao gồm thời gian trình duyệt tải hình ảnh hoặc hiển thị giao diện. Số VUs cũng không đồng nghĩa với số request/giây, vì mỗi người dùng còn chờ phản hồi và nghỉ giữa các tác vụ. 

1. **Kiến trúc và mô hình người dùng ảo**   
   Trong bài thực hành, nhóm chia Locust thành các phần để dễ hiểu cách dữ liệu đi qua hệ thống:

| Thành phần | Vai trò trong bài EShop |
| ----- | ----- |
| File kịch bản Python | Khai báo loại người dùng, hành vi và cấu hình tải |
| HttpUser và HTTP client | Giữ trạng thái của từng VU, gửi HTTP đến backend |
| Greenlet/gevent | Điều phối việc chạy đồng thời của các VU |
| LoadTestShape | Trả về số VU mục tiêu và tốc độ tạo người dùng theo thời gian |
| Thống kê Locust | Tổng hợp request, lỗi, thời gian phản hồi và xuất CSV/HTML |
| Backend EShop | Xác thực, truy vấn SQLite và xử lý checkout |

   Luồng của bài thử có thể tóm tắt: script Python → HTTP client của VU → Backend EShop → SQLite → response → kiểm tra và thống kê. Các công cụ tạo tải nằm bên ngoài kiến trúc EShop.

   Greenlet là đơn vị thực thi được điều phối trong tiến trình, không có nghĩa mỗi VU có một CPU riêng. Một tác vụ chờ HTTP cho phép các VU khác tiếp tục thực hiện công việc. Tuy nhiên, nếu script tính toán nặng hoặc máy phát tải quá tải thì việc tạo request vẫn bị ảnh hưởng. Nhóm chưa đo mức tiêu thụ bộ nhớ riêng cho mỗi VU, nên không đưa ra kết luận Locust nhẹ hơn công cụ khác bao nhiêu lần.

2. **Một số khái niệm được dùng trong script**

| Khái niệm | Cách nhóm sử dụng |
| ----- | ----- |
| HttpUser | Lớp cơ sở cho người dùng gọi HTTP |
| @task và tasks | Xác định tác vụ và trọng số lựa chọn |
| between(1, 3) | Nghỉ ngẫu nhiên 1–3 giây sau tác vụ |
| on_start() | Khởi tạo trạng thái, lấy tài khoản và login khi cần |
| on_stop() | Trả tài khoản về hàng đợi |
| catch_response | Cho phép tự kiểm tra và đánh dấu response thành công/thất bại |
| StopUser | Kết thúc VU, dùng khi Smoke hoàn thành hoặc login lỗi |
| name của request | Gom nhiều URL động về một dòng thống kê như /api/products/:id |
| LoadTestShape.tick() | Quy định mục tiêu tải theo thời gian; trả None để kết thúc shape |

   Các chỉ số nhóm sử dụng gồm tổng request, số lỗi, thời gian phản hồi trung bình, P50/P90/P95/P99 và RPS. Thời gian phản hồi của request không bao gồm think time của tác vụ. Vì vậy, muốn hiểu một VU tạo bao nhiêu tải thì cần xem cả thời gian phản hồi lẫn thời gian nghỉ.

   Vòng đời thực hiện gồm: Nạp script và CSV → tạo VU → chạy on_start() → thực hiện tác vụ → dừng và xuất thống kê. Các hàm gửi request được đặt trong common.py; bốn file kịch bản kế thừa để dùng lại. 

### 5.3.2 Thiết kế và thực thi kịch bản kiểm thử trên EShop <a id="5-3-2-thiết-kế-và-thực-thi-kịch-bản-kiểm-thử-trên-eshop"></a>

Nhóm tổ chức phần demo các mức: kiểm tra cài đặt bằng Smoke, bài cơ bản bằng Baseline, bài phức tạp bằng Spike. Endurance là bài bổ sung thực hiện sau Baseline và Spike. Đây là thiết kế thực hành, tình trạng chạy thực tế được trình bày riêng ở mục kết quả.

| Kịch bản | Luồng hoặc tỷ lệ workload | Số người dùng và thời lượng | Mục đích |
| ----- | ----- | ----- | ----- |
| Smoke | Login → search → detail → checkout, mỗi bước một lần/VU | 2 VUs, cửa sổ 1 phút | Kiểm tra môi trường, tài khoản, JWT và assertions |
| Baseline | 70% search/list, 25% detail, 5% checkout | Mục tiêu 50 VUs trong 5 phút | Lấy mốc P50, P95, P99, RPS và lỗi |
| Spike | Giống Baseline, tài khoản thử riêng, không coupon | 50 VUs 1 phút → tăng lên 500 trong 30 giây → giữ 2 phút → giảm tải và theo dõi 90 giây | Quan sát độ trễ, lỗi và khả năng phục hồi |
| Endurance | 90% search/list, 10% detail | Mục tiêu 50 VUs trong 30 phút | Quan sát sự thay đổi khi xử lý yêu cầu liên tục |

Ở Smoke, VU làm xong luồng sẽ dừng ngay, không lặp đến hết một phút. Nếu login, search hoặc detail không thực hiện được thì VU dừng, không checkout với dữ liệu thiếu. Trong Baseline và Spike, các tác vụ được chọn ngẫu nhiên theo trọng số 70/25/5. Tỷ lệ này không phải cam kết đúng tỷ lệ số HTTP request, vì còn có login đầu phiên và request catalog phụ.

Từ khóa được khai báo trong code gồm iphone, samsung, macbook, airpods, keychron, pro, tai nghe. Bên trong tác vụ search/list, 30% lần chọn dùng chuỗi rỗng để xem danh sách, 70% còn lại chọn ngẫu nhiên một từ khóa. Cách này tương tự nhánh k6; JMeter và Gatling đang dùng từ khóa cố định phone ở Baseline nên đầu vào chưa hoàn toàn giống nhau.

Trong 90 giây cuối của Spike, nhóm chia thành 30 giây giảm từ 500 về 50 VUs và 60 giây giữ 50 VUs để quan sát phục hồi. Baseline và Endurance đặt mục tiêu 50 VUs ngay đầu bài; máy vẫn cần một khoảng ngắn để khởi tạo người dùng. Khi phân tích phải xem số VU thực tế trong history, không chỉ nhìn cấu hình mục tiêu.

1. **Bảng tổng hợp bốn kịch bản** 

| Bài thử  | Thời lượng thực khoảng (giây)  | VUs cao nhất thực tế  | Tổng request  | P50 (ms)  | P90 (ms)  | P95 (ms)  | P99 (ms)  | RPS Locust  | Lỗi (%)  |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Smoke | 62,08 | 2 | 8 | 6,00 | 16,00 | 16,00 | 16,00 | 254,99 | 0,00 |
| Baseline | 302,39 | 50 | 7.593 | 2,00 | 4,00 | 7,00 | 24,00 | 25,25 | 0,00 |
| Spike | 302,44 | 500 | 41.955 | 3,00 | 8,00 | 10,00 | 30,00 | 139,68 | 0,00 |
| Endurance | 1.802,35 | 50 | 44.231 | 2,00 | 4,00 | 5,00 | 8,00 | 24,57 | 0,0045 |

   Thời lượng thực ở bảng tính từ khi mở tiến trình Locust đến khi tiến trình kết thúc, có cả phần khởi tạo và ghi báo cáo. RPS Locust được giữ đúng từ CSV. Smoke hoàn thành trước lần lấy mẫu history đầu, nên số 2 VUs được xác minh từ runner log, không lấy giá trị 0 sau khi hai VU đã dừng làm tải đỉnh. Để tránh nhầm cách chia thời gian, nhóm kiểm tra thêm tổng request/thời lượng tiến trình: smoke: 0,13 req/s, baseline: 25,11 req/s, spike: 138,72 req/s, endurance: 24,54 req/s. Riêng Smoke, người dùng hoàn tất một luồng rồi dừng sớm, nên RPS Locust không biểu diễn mức tải duy trì một phút.

2. **Đánh giá Smoke Test**  
   **Mục tiêu:** Kiểm tra các bước login → search → detail → checkout có thực hiện được trước khi chạy tải cao hơn.

   Với 2 VUs, nhóm ghi nhận 8 request và không có lỗi: mỗi API được gọi 2 lần. Hai checkout đều trả orderId hợp lệ và tổng số đơn trong database tăng thêm 2. Kết quả cho thấy script đọc được tài khoản CSV, đăng nhập và dùng JWT cho checkout; các phản hồi đạt điều kiện kiểm tra hiện có.

   P50 là 6 ms, P95/P99 khoảng 16 ms. Những số này chỉ mô tả lần Smoke, chưa đủ để kết luận khả năng chịu tải vì số mẫu rất nhỏ. Hai VU hoàn thành luồng rồi dừng sớm trong cửa sổ một phút, nên RPS của Smoke không dùng làm thông lượng duy trì của hệ thống.

   **Đánh giá:** Smoke đạt mục đích kiểm tra ban đầu, có thể chuyển sang các bài tải. Kết quả chưa thay thế kiểm thử mọi nghiệp vụ hoặc kiểm tra đầy đủ nội dung từng đơn hàng.

3. **Đánh giá Baseline Load Test**

   **Mục tiêu:** Đánh giá EShop ở mức 50 VUs trong 5 phút, với workload 70% search/list, 25% detail và 5% checkout; lấy kết quả làm mốc so sánh.

| Chỉ số | Kết quả |
| ----- | ----- |
| Tổng request | 7.593 |
| P50 / P95 / P99 | 2 / 7 / 24 ms |
| Thông lượng | 25,25 request/giây |
| Request thất bại | 0 |
| Checkout được lưu thành đơn | 363 |
| CPU backend trung bình / cao nhất mẫu | 0,20% / 1,43% |
| RAM RSS cao nhất / cuối bài | 74,26 / 72,09 MB |

   P95 7 ms thấp hơn mục tiêu 500 ms; tỷ lệ lỗi 0% thấp hơn 1%. Thông lượng 25,25 request/giây nằm trong khoảng tham chiếu 20–40 request/giây của proposal. P99 24 ms cao hơn P95 cho thấy có một nhóm request chậm hơn phần lớn, nhưng ở lần chạy này vẫn thấp hơn mốc phản hồi chung mà nhóm đặt ra.

   CPU trung bình 0,20% và RAM cuối bài 72,09 MB đều dưới mức mục tiêu. Chưa thấy dấu hiệu cạn CPU hoặc RAM trong các mẫu đã thu. Tuy nhiên, đây là bài lab trên dữ liệu EShop nhỏ, có think time; không dùng CPU thấp để suy ra hệ thống có thể xử lý mọi mức tải cao hơn.

   **Đánh giá**: Baseline đáp ứng các tiêu chí đã đặt trong môi trường thực nghiệm. Nhóm sử dụng P95, RPS, lỗi và tài nguyên của bài này làm mốc đối chiếu với Spike.

4. **Đánh giá Spike Test** 

   **Mục tiêu:** Quan sát phản ứng khi tải tăng từ 50 lên 500 VUs trong 30 giây, giữ tải cao rồi giảm về mức bình thường. Workload giống Baseline, mỗi VU dùng tài khoản thử riêng và không có coupon.

   Toàn bài có 41.955 request, 0 lỗi và 2.091 đơn hàng được lưu. P50/P95/P99 lần lượt là 3/10/30 ms; RPS tổng hợp khoảng 139,68.

| Giai đoạn | Giây từ lúc bắt đầu | VUs thực trong history | Request xấp xỉ theo mốc | Lỗi | RPS theo chênh lệch count | Trung vị P95 history (ms) | P95 history cao nhất (ms) |
| ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- |
| Trước tăng tải | 0–60 | 50–50 | 1542 | 0 | 25,70 | 7,00 | 9,00 |
| Tăng tải | 60–90 | 58–495 | 4788 | 0 | 159,60 | 34,00 | 37,00 |
| Giữ tải đỉnh | 90–210 | 500–500 | 29816 | 0 | 248,47 | 9,00 | 31,00 |
| Giảm tải | 210–240 | 59–497 | 4316 | 0 | 143,87 | 8,50 | 11,00 |
| Theo dõi phục hồi | 240–299 | 50–50 | 1446 | 0 | 24,51 | 7,00 | 8,00 |

   **Khi tăng tải:** Thời gian phản hồi tăng rõ hơn trong đoạn tạo thêm người dùng. Đoạn này cũng phát sinh login của các VU mới theo code on_start(). Nhóm chưa đo riêng mức đóng góp của từng yếu tố nên không khẳng định login là nguyên nhân duy nhất làm độ trễ tăng.

   **Khi giữ 500 VUs**: RPS đạt khoảng 248,47, xấp xỉ 9,8 lần Baseline, và không có request thất bại. Điều này cho thấy EShop xử lý được workload đã chọn tại mức 500 VUs trong khoảng giữ tải của lần thử; chưa xác định đây là giới hạn tối đa của hệ thống.

   **Tài nguyên:** CPU backend trung bình toàn bài khoảng 0,79%, cao nhất mẫu 4,95%. RAM RSS đạt đỉnh 161,48 MB và cuối bài còn khoảng 85,05 MB. Mức sử dụng RAM tăng khi tạo tải cao, sau đó giảm, nhưng chưa trở lại hoàn toàn mức trước Spike.

   **Đánh giá phục hồi:** RPS và chỉ số phản hồi trong history cuối bài trở về gần mức trước tăng tải. Vì vậy, nhóm ghi nhận khả năng phục hồi về mặt API trong khoảng quan sát. Không kết luận toàn bộ tài nguyên đã trở về ban đầu hoặc gán recovery time chính xác khi chưa có tiêu chí đo thời điểm phục hồi.

5. **Đánh giá Endurance Test**  
   Mục tiêu: Theo dõi EShop khi duy trì 50 VUs trong 30 phút với 90% search/list và 10% detail. Bài này không login, checkout hoặc tạo đơn hàng.

   Toàn bài ghi nhận 44.231 request; P50/P95/P99 lần lượt là 2/5/8 ms, RPS khoảng 24,57. Có 2 lỗi Invalid JSON, tương đương khoảng 0,0045% tổng request.

| Chỉ số theo dõi | Khoảng 5 phút đầu | Khoảng 5 phút cuối |
| ----- | ----- | ----- |
| RPS theo chênh lệch count | 24,88 | 25,00 |
| Trung vị các mẫu P95 history | 4 ms | 5 ms |
| RAM backend trung bình | 71,26 MB | 72,90 MB |
| Số lỗi trong khoảng so sánh | 0 | 0 |

   Thống kê request, P95 và lỗi thô vẫn giữ nguyên và được chú thích; chưa tính lại P95 sau lọc vì không có dữ liệu thời gian phản hồi riêng từng request. Do log lỗi chưa lưu mã HTTP/body, nhóm không quy riêng hai lỗi đó cho backend.

   Ngoài cửa sổ nhiễu, CPU backend trung bình khoảng 0,17%, cao nhất mẫu 1,95%; RAM RSS cao nhất khoảng 73,45 MB và cuối bài khoảng 72,65 MB. RPS đầu/cuối gần nhau, trung vị P95 history tăng nhẹ từ 4 lên 5 ms và RAM trung bình tăng khoảng 1,64 MB giữa hai khoảng so sánh. Các thay đổi này chưa cho thấy sự suy giảm rõ rệt trong workload đọc đã thử.

   Đánh giá: Các chỉ số API và tài nguyên ở đầu/cuối bài khá ổn định trong thời gian quan sát. Tuy nhiên, lần chạy có gián đoạn môi trường nên không xem đây là minh chứng về 30 phút hoạt động liên tục hoàn toàn không gián đoạn. Bài chỉ có search/detail và chưa đủ để kết luận về độ bền của checkout hoặc khẳng định hệ thống không có memory leak.

### 5.3.3 Đối chiếu SLO Baseline <a id="5-3-3-đối-chiếu-slo-baseline"></a>

| Chỉ số | Mục tiêu | Kết quả Baseline | Đánh giá |
| ----- | ----- | ----- | ----- |
| P95 | <500 ms | 7 ms | Đạt |
| Tỷ lệ lỗi | <1% | 0% | Đạt |
| Thông lượng | Tham chiếu 20–40 request/giây | 25,25 request/giây | Trong khoảng tham chiếu |
| CPU backend trung bình | <80% tổng năng lực máy (tổng 24GB) | 0,20% | Đạt |
| RAM backend cuối bài | <300 MB | 72,09 MB RSS | Đạt |

### 5.3.4 Điểm mạnh, điểm yếu và chế độ thất bại của Locust <a id="5-3-4-điểm-mạnh,-điểm-yếu-và-chế-độ-thất-bại-của-locust"></a>

1. **Điểm mạnh của công cụ**

* Kịch bản Python rõ ràng, dễ bảo trì và tái sử dụng: Locust định nghĩa hành vi người dùng bằng mã Python nên có thể tổ chức logic thành hàm và module, quản lý bằng Git và kiểm tra riêng từng điều kiện nghiệp vụ. Trong phần EShop, nhóm đưa thao tác dùng chung vào `common.py`, sau đó tái sử dụng cho Smoke, Baseline, Spike và Endurance. Khi thay đổi cách login hoặc checkpoint cho API sản phẩm, nhóm có thể sửa ở một nơi thay vì sao chép nhiều lần trong các kịch bản. 

* Mô phỏng các luồng nghiệp vụ có trạng thái: Các thành phần `HttpUser`, `on_start()`, `@task` và `between(1, 3)` cho phép mô tả quá trình một khách hàng đăng nhập, tìm kiếm, xem chi tiết và đặt hàng. Nhóm dùng JWT và tài khoản thử để giữ ngữ cảnh giữa các request. Đây là điểm thuận lợi khi thử nghiệm API checkout yêu cầu xác thực, so với việc chỉ bắn các yêu cầu GET rời rạc. 

* Điều chỉnh tải theo thời gian linh hoạt: Với `LoadTestShape`, nhóm có thể khai báo trực tiếp các giai đoạn tăng, giữ và giảm số VU. Bài Spike của EShop tăng từ 50 lên 500 VU, giữ tải rồi giảm xuống để quan sát phục hồi. Cách thể hiện bằng mã giúp tái chạy kịch bản với cùng mục tiêu tải và giải thích rõ từng giai đoạn trong seminar.

* Có giao diện quan sát và khả năng xuất kết quả: Web UI cung cấp thống kê request, biểu đồ tải, thời gian phản hồi và lỗi; chế độ headless hỗ trợ chạy bằng lệnh và xuất CSV/HTML để phân tích sau kiểm thử. Trong báo cáo, nhóm đối chiếu các chỉ số RPS, P95, P99 và failures với dữ liệu CPU/RAM backend do script độc lập thu thập.

* Có khả năng mở rộng bằng worker: Locust hỗ trợ kiến trúc master/worker để phân phối việc tạo người dùng ảo sang nhiều tiến trình hoặc máy. Điều này hữu ích khi máy phát tải đơn không theo kịp mục tiêu, nhưng chỉ mang lại lợi ích khi đủ tài nguyên và dữ liệu tài khoản được phân phối đúng. Phần master/worker ở đây là khả năng của công cụ, chưa được xem là kết quả benchmark phân tán của nhóm.

2. **Điểm yếu của công cụ**

* Chưa có bộ ghi và phát lại thao tác trình duyệt tích hợp tương đương JMeter Recorder: Locust không trực tiếp ghi lại thao tác trên website để sinh ngay kịch bản Python hoàn chỉnh. Với EShop, nhóm phải thu request bằng Chrome DevTools/HAR, chọn các API cần đo và tự xử lý tham số động, JWT, dữ liệu checkout trước khi phát lại. Đây là quy trình bán tự động; nếu đưa thẳng request thô vào kiểm thử mà không thay dữ liệu phiên, nhiều VU có thể dùng chung token hoặc tạo request không hợp lệ.

* Cần kiến thức Python và hiểu nghiệp vụ: Những thao tác như đọc CSV, cấp tài khoản, kiểm tra JSON, quản lý vòng đời VU và báo lỗi bằng `catch_response=True` phải được lập trình cẩn thận. Script chạy được và nhận HTTP 200 chưa chứng minh nghiệp vụ đúng: chẳng hạn checkout cần kiểm tra `orderId` hợp lệ và đối chiếu đơn đã được tạo khi mục tiêu thử nghiệm yêu cầu. Khi logic kiểm tra sai, kết quả có thể được báo thành công giả. 

* Kiểm tra SLO ở cuối bài cần hiện thực bổ sung: Locust cung cấp các chỉ số phân vị và lỗi, nhưng việc dùng chúng để tự quyết định một lần chạy PASS/FAIL theo ngưỡng P95, error rate và RPS cần thêm logic hoặc cơ chế chạy phù hợp. 

* Không thay thế công cụ đo trải nghiệm trình duyệt hay giám sát máy chủ: Bài thực nghiệm EShop hiện gọi REST API nên các số đo phản ánh phản hồi HTTP, không đo thời gian tải trang, thực thi JavaScript hoặc render giao diện. Thống kê HTTP của Locust cũng không trực tiếp cho biết CPU/RAM tiến trình Node.js; nhóm cần chạy `monitor_resources.py` trong cùng khoảng thời gian và đồng bộ mốc thời gian với kết quả tải.

# VI. So sánh <a id="vi-so-sánh"></a>

## 6.1. So sánh Đối chiếu Trực tiếp giữa k6, JMeter và Locust <a id="6-1-so-sánh-đối-chiếu-trực-tiếp-giữa-k6,-jmeter-và-locust"></a>

1. **Về Kiến trúc Concurrency & Mức tiêu hao Tài nguyên Máy phát tải:**

   * Grafana k6: Sử dụng mô hình Goroutine (Go). Mỗi người dùng ảo (VU) chỉ tốn từ 2 KB đến 4 KB RAM, được điều phối trong User-space. Hiệu quả sử dụng tài nguyên cao nhất, hầu như không bị nghẽn CPU do Context Switching.

   * Apache JMeter: Sử dụng mô hình Thread-per-User (Java JVM). Mỗi VU ánh xạ trực tiếp thành 1 OS Thread, tiêu tốn 1 MB đến vài MB RAM. Khi số lượng luồng tăng cao (hàng trăm đến hàng nghìn Threads), máy phát tải dễ bị nghẽn CPU nghiêm trọng do chuyển đổi ngữ cảnh liên tục và đối mặt nguy cơ tràn bộ nhớ JVM Heap (OutOfMemory).

   * Locust: Sử dụng mô hình Coroutine (Gevent Greenlet trên Python). Tiêu tốn bộ nhớ ở mức thấp đến trung bình, nhẹ hơn JMeter nhiều lần. Tuy nhiên, do vướng cơ chế Global Interpreter Lock (GIL) của Python, một tiến trình đơn chỉ chạy được trên 1 nhân CPU, muốn tận dụng tối đa máy chủ bắt buộc phải chạy ở chế độ phân tán Master - Worker.

2. **Về Trải nghiệm Phát triển Kịch bản & Quản lý Phiên bản**  

   * Grafana k6: Kịch bản là mã nguồn JavaScript ES6+ (Code-as-Test). Rất dễ dàng quản lý phiên bản qua Git, đọc hiểu mã nguồn, tạo pull request và thực hiện code review trong quy trình phát triển phần mềm chuẩn.

   * Apache JMeter: Kịch bản được lưu dưới dạng tệp XML cồng kềnh (.jmx). Rất khó so sánh thay đổi (diff) hoặc hợp nhất (merge) mã nguồn trên Git khi làm việc nhóm; phụ thuộc nhiều vào giao diện kéo thả Swing GUI.

   * Locust: Kịch bản là mã Python thuần túy. Thừa hưởng toàn bộ tính trong sáng, dễ đọc của cú pháp Python; quản lý phiên bản, kiểm thử đơn vị cho chính kịch bản và tái sử dụng mã nguồn cực kỳ thuận lợi.

3. **Về Cơ chế Kiểm định & Tích hợp Tự động hóa CI/CD:**

   * Grafana k6: Hỗ trợ mạnh mẽ nhất cho đường ống CI/CD. Cung cấp cơ chế Thresholds tích hợp trực tiếp trong mã kịch bản; nếu vi phạm SLO, k6 tự động trả về mã thoát khác 0 (non-zero exit code) để dừng pipeline tự động.

   * Apache JMeter: Hạn chế hơn trong tự động hóa hiện đại. Phải kích hoạt chế độ dòng lệnh Non-GUI, xuất tệp log kết quả (.jtl) và cần thêm công cụ hoặc plugin ngoài để phân tích ngưỡng đạt/hỏng.

   * Locust: Hỗ trợ chế độ chạy dòng lệnh (--headless) tích hợp vào CI/CD, có thể kiểm tra ngưỡng thông qua mã Python custom, tuy nhiên chưa có sẵn bộ định nghĩa ngưỡng cam kết (SLO Thresholds) tiện lợi như k6.

4. **Về Phạm vi Giao thức & Khả năng Ứng dụng AI:**

   * Grafana k6: Tối ưu chuyên sâu cho các giao thức Web hiện đại (HTTP/1.1, HTTP/2, WebSocket, gRPC). Cấu trúc mã nguồn JavaScript cực kỳ tương thích với các mô hình ngôn ngữ lớn (AI/LLM) trong việc tự động sinh kịch bản từ tệp HAR/OpenAPI và kiểm toán lỗi ngầm.

   * Apache JMeter: Đứng đầu về độ phủ giao thức (HTTP, JDBC kết nối trực tiếp database, hàng đợi JMS, FTP, SMTP, LDAP, TCP). Ngược lại, khả năng kết hợp với AI rất thấp do định dạng XML của JMeter quá phức tạp, AI thường xuyên sinh sai cấu trúc thẻ.

   * Locust: Mặc định tập trung vào HTTP/HTTPS, nhưng có thể mở rộng kiểm thử bất kỳ giao thức nào thông qua thư viện Python bên ngoài. Tương thích rất tốt với AI nhờ tính phổ biến và sự mạch lạc của mã Python.

## 6.2. Bảng Ma trận So sánh Tổng hợp <a id="6-2-bảng-ma-trận-so-sánh-tổng-hợp"></a>

| Tiêu chí so sánh   | Grafana k6   | Apache JMeter  | Locust  |
| ----- | ----- | ----- | ----- |
| Mô hình VU & Quản lý bộ nhớ  | 1 Goroutine (~2-4 KB RAM) → Rất nhẹ, hiệu năng cực cao  | 1 OS Thread (~1-2 MB RAM) → Tiêu tốn tài nguyên rất lớn  | 1 Greenlet (Coroutine) → Khá nhẹ, bị ràng buộc bởi Python GIL  |
| Phương thức định nghĩa kịch bản  | Code-as-Test (JavaScript ES6+)  | GUI Kéo thả / Tệp XML  | Code-as-Test (Python thuần)  |
| Hỗ trợ Git / Code Review  | Rất tốt (Mã JS gọn gàng)  | Kém (Tệp XML cồng kềnh, khó diff/merge)  | Rất tốt (Mã Python trực quan)  |
| Giao diện trực quan (UI)  | Không có GUI (dùng CLI, đẩy metric sang Grafana)  | Desktop Swing GUI hoàn chỉnh  | Web UI trực quan tích hợp sẵn (Real-time charts)  |
| Hỗ trợ CI/CD & Đánh giá SLO  | Native Thresholds, non-zero exit code (Rất mạnh)  | Cần qua Non-GUI CLI & Plugin bên thứ ba  | Headless mode, cần tự viết logic kiểm tra ngưỡng  |
| Độ phủ giao thức mạng  | Web hiện đại (HTTP, WS, gRPC)  | Đa dạng nhất (HTTP, JDBC, JMS, FTP, LDAP, TCP...)  | HTTP/HTTPS (các giao thức khác cần tự viết client Python)  |
| Khả năng kết hợp với AI (LLM)  | Tối ưu nhất (Dễ sinh mã, dễ audit, dễ bảo trì)  | Kém (AI sinh sai cấu trúc XML)  | Tốt (Cú pháp Python dễ sinh bằng Prompt)  |
| Kiểm thử phân tán (Distributed Mode)  | k6 Cloud / k6-operator trên Kubernetes  | Master - Slaves qua Java RMI (Cấu hình phức tạp)  | Master - Workers qua ZeroMQ (Cực kỳ đơn giản)  |

## 6.3. So sánh Kết quả Thực nghiệm Thực tế trên Hệ thống EShop <a id="6-3-so-sánh-kết-quả-thực-nghiệm-thực-tế-trên-hệ-thống-eshop"></a>

Khi chạy cùng một mô hình hành vi người dùng (Workload 70% Search - 25% Detail - 5% Buy): 

1. **Tại mức tải Baseline (50 Virtual Users, 5 phút):**

   * k6: Đạt 7,457 requests, thông lượng 24.75 req/s, P95 = 2.64 ms (toàn cục), tỷ lệ lỗi 0.00%. Máy phát tải chỉ tốn ~15 MB RAM.

   * Locust: Đạt 7,593 requests, thông lượng 25.25 req/s, P95 = 7.00 ms, tỷ lệ lỗi 0.00%. Máy phát tải tốn ~45 MB RAM.

   * JMeter: Đạt 46,038 requests, thông lượng 153.84 req/s, P95 = 4.00 ms, tỷ lệ lỗi 12.85%. Máy phát tải tốn ~350 MB RAM. ⇒ Nhận xét: k6 và Locust phản ánh chính xác nhất nhịp điệu người dùng thật nhờ áp dụng thời gian nghỉ ngẫu nhiên (Think Time 1-3 giây) nên có số lượng request và thông lượng gần như tương đương tuyệt đối. JMeter phát tải theo vòng lặp dồn dập khiến số request tăng vọt, gây nghẽn cổng mạng TIME_WAIT ngay trên máy client.

2. **Tại mức tải Spike & Stress Test (50 lên 500 Virtual Users):**

   * k6: Đạt thông lượng trung bình 199.38 req/s, P95 toàn cục = 4.31 ms, P99 toàn cục = 8.90 ms (riêng endpoint checkout đạt P99 = 20.90 ms và Max = 36.41 ms), tỷ lệ lỗi 0.00%, hệ thống tự phục hồi 100% về độ trễ < 2 ms sau đỉnh tải

   * Locust: Thông lượng trung bình toàn bài đạt 139.68 req/s (đạt đỉnh 248.47 req/s ở giai đoạn duy trì 500 VUs), P95 = 10.00 ms, P99 = 30.00 ms, tỷ lệ lỗi 0.00%, ghi nhận khả năng phục hồi hoàn toàn sau đợt sốc tải.

   * JMeter: Đẩy thông lượng đỉnh lên > 1,100 req/s, P95 = 215.00 ms, P99 = 497.00 ms, tỷ lệ lỗi tăng vọt lên 77.96% do bão hòa kết nối mạng và khóa nghẽn cơ sở dữ liệu SQLite (SQLITE_BUSY). ⇒ Nhận xét: k6 và Locust chứng minh được độ đàn hồi và khả năng tự phục hồi của ứng dụng trong môi trường tải lớn có kiểm soát. JMeter chứng minh được giá trị trong bài thử thách phá hủy (Stress Test), giúp tìm ra giới hạn gãy đổ của cơ sở dữ liệu đơn luồng ghi SQLite.

## 6.4. Quyết định Lựa chọn Công cụ <a id="6-4-quyết-định-lựa-chọn-công-cụ"></a>

1. **Chọn Grafana k6 khi**

   * Dự án ưu tiên tự động hóa kiểm thử trong đường ống CI/CD (DevOps, Shift-Left Testing).

   * Hệ thống cần kiểm thử là Web API, kiến trúc Microservices, RESTful, WebSockets hoặc gRPC.

   * Đội ngũ dự án là Lập trình viên hoặc Kỹ sư QA Automation đã quen thuộc với JavaScript / TypeScript.

   * Muốn ứng dụng sức mạnh của Trí tuệ Nhân tạo (AI/LLM) để tự động sinh và tinh chỉnh kịch bản kiểm thử.

   * Môi trường kiểm thử có tài nguyên máy phát tải giới hạn (cần tối ưu CPU/RAM tối đa).

2. **Chọn Apache JMeter khi**

   * Ứng dụng doanh nghiệp có kiến trúc tích hợp phức tạp, đòi hỏi kiểm thử đa giao thức (truy vấn trực tiếp Database qua JDBC, kiểm thử Message Broker JMS, giao thức FTP, LDAP, Mail server).

   * Đội ngũ kiểm thử ưa chuộng giao diện đồ họa trực quan (GUI), quen với việc kéo thả cấu hình kịch bản thay vì viết mã nguồn.

   * Cần tận dụng kho plugin khổng lồ và sự hỗ trợ dồi dào từ cộng đồng nguồn mở lâu đời nhất hiện nay.

3. **Chọn Locust khi**

   * Ngăn xếp công nghệ của dự án và thế mạnh cốt lõi của đội ngũ kỹ sư là ngôn ngữ Python.

   * Kịch bản kiểm thử đòi hỏi xử lý logic nghiệp vụ tùy biến phức tạp (tính toán thuật toán, tương tác dữ liệu nâng cao) mà các công cụ khác khó biểu diễn.

   * Cần một công cụ có giao diện Web UI hiển thị biểu đồ thời gian thực tích hợp sẵn mà không cần cài đặt thêm hệ thống giám sát bên ngoài.

   * Cần mở rộng quy mô kiểm thử phân tán nhanh chóng (Distributed Testing qua Master - Worker) chỉ với vài câu lệnh đơn giản.

# VII. Phân tích Bottleneck & Bài học thực tế <a id="vii-phân-tích-bottleneck-&-bài-học-thực-tế"></a>

## 7.1 Tổng quan và Phân loại Nút thắt Hiệu năng (Bottleneck Taxonomy) <a id="7-1-tổng-quan-và-phân-loại-nút-thắt-hiệu-năng-bottleneck-taxonomy"></a>

* Trong kỹ thuật kiểm thử hiệu năng, Điểm nghẽn (Bottleneck) là vị trí tài nguyên hoặc thành phần kiến trúc bị giới hạn năng lực xử lý, kéo theo sự suy giảm hiệu năng nghiêm trọng của toàn bộ hệ thống dưới áp lực tải.

* Dựa trên quá trình khảo sát lý thuyết và đối chiếu thực nghiệm, nhóm hệ thống hóa 4 nhóm điểm nghẽn chính thường gặp trong các hệ thống phần mềm nhiều tầng:

  * Tầng Ứng dụng:

    * Dấu hiệu nhận biết: CPU ứng dụng chạm ngưỡng 100%, bộ nhớ RAM tăng tịnh tiến tuyến tính không giảm, tiến trình bị treo hoặc sập (Crash).

    * Nguyên nhân cốt lõi: Thuật toán kém tối ưu (O(N²), đệ quy sâu); phép toán tốn CPU (mã hóa bcrypt, parse JSON dung lượng lớn); rò rỉ bộ nhớ (Memory Leak) do không thu hồi biến toàn cục, event listener hoặc bộ đệm.

  * Tầng Cơ sở dữ liệu (Database Layer):

    * Dấu hiệu nhận biết: Độ trễ API tăng vọt dù CPU máy chủ vẫn thấp; phát sinh lỗi tranh chấp khóa (Lock Contention) hoặc lỗi timeout truy vấn.

    * Nguyên nhân cốt lõi: Truy vấn chậm (Slow Query) do thiếu chỉ mục (Index); lỗi N+1 Query; cơ chế khóa tệp/khóa bảng (Single-writer Lock); bão hòa hồ kết nối (Connection Pool Exhaustion).

  * Tầng Hạ tầng & Mạng (Network & Infra):

    * Dấu hiệu nhận biết: Tỷ lệ rớt gói tin cao, độ trễ bắt tay mạng tăng, lỗi từ chối kết nối.

    * Nguyên nhân cốt lõi: Giới hạn băng thông, cạn kiệt dải cổng tạm thời; thời gian chờ đóng socket quá dài; nghẽn I/O đĩa cứng (Disk I/O Bottleneck).

  * Tầng Máy phát tải (Load Generator Layer):

    * Dấu hiệu nhận biết: Kết quả kiểm thử báo lỗi hàng loạt hoặc độ trễ cao bất thường, nhưng tài nguyên máy chủ SUT vẫn ở trạng thái rảnh rỗi.

    * Nguyên nhân cốt lõi: Nghẽn CPU/RAM trên máy phát tải; hiện tượng Context Switching quá mức (mô hình Thread-per-User của JMeter); hiện tượng bỏ sót hàng đợi (Coordinated Omission) trong Closed Loop Model.

## 7.2 Phân tích Điểm nóng Hiệu năng trên Hệ thống Thử nghiệm EShop <a id="7-2-phân-tích-điểm-nóng-hiệu-năng-trên-hệ-thống-thử-nghiệm-eshop"></a>

Từ các số liệu thực nghiệm đo đạc được trên cả ba công cụ (Grafana k6, Apache JMeter và Locust), nhóm nhận diện được 2 điểm nóng hiệu năng cốt lõi và 1 hiện tượng nghẽn do môi trường đo kiểm:

1. **Nút thắt Tranh chấp Khóa ghi Cơ sở dữ liệu**

   * Hiện tượng quan sát được:

     * Trong khi các API đọc (GET /api/products, GET /api/products/:id) chiếm tới 83.6% lưu lượng nhưng luôn giữ mức độ trễ P95 <= 2.4 ms, thì API ghi đơn hàng POST /api/checkout lại có độ trễ cao nhất toàn hệ thống ở mọi phân vị (P50 = 11.48 ms, P95 = 13.29 ms, P99 = 14.05 ms).

     * Khi bơm tải đột biến lên 500 VUs trong bài Spike Test, trong khi P95 của endpoint Checkout vẫn duy trì ổn định ở mức 12.29 ms, thì đuôi trễ phân vị cao P99 đã tăng vọt lên 20.90 ms và độ trễ cực đại (Max) chạm ngưỡng 36.41 ms (tăng gấp 2.4 lần so với mức Max 15.13 ms ở Baseline). Đặc biệt, trong bài kiểm thử với JMeter ở nhịp gửi tải dồn dập, cơ sở dữ liệu đã kích hoạt lỗi nghiêm trọng: SQLITE_BUSY: database is locked.

   * Nguyên nhân kỹ thuật sâu xa:

     * EShop sử dụng cơ sở dữ liệu dựa trên tệp cục bộ (File-based Database) là SQLite.

     * SQLite vận hành theo cơ chế Single-writer Lock (Khóa ghi độc quyền đơn luồng): tại một thời điểm, chỉ cho phép duy nhất một tiến trình thực hiện thao tác ghi (INSERT/UPDATE/DELETE) vào tệp database.sqlite. Trong khi đó, các thao tác đọc (SELECT) được xử lý đồng thời qua khóa chia sẻ (Shared Lock).

     * Khi hàng trăm Virtual Users đồng thời kích hoạt hành vi Checkout, hàng trăm câu lệnh ghi giao dịch dồn về tầng DB. Driver Node.js buộc phải xếp hàng tuần tự hóa các truy vấn (Write Serialization Queue). Hàng đợi càng dài thì độ trễ của người dùng cuối càng bị kéo giãn (tạo ra hiện tượng Tail Latency tại phân vị P99). Khi thời gian chờ vượt quá giới hạn cấu hình busy_timeout, SQLite trả về lỗi bận tệp và từ chối xử lý đơn hàng.

2. **Điểm nóng Mã hóa & Ký số tại API Xác thực**

   * Hiện tượng quan sát: Phân vị P99 của endpoint Đăng nhập đạt 5.81 ms ở Baseline (cao gấp 3.2 lần so với P50 = 1.81 ms), và khi chịu tải 500 VUs ở bài Spike thì P95 tăng vọt lên 4.80 ms (tăng 60.5% so với Baseline)

   * Nguyên nhân kỹ thuật: Endpoint này thực thi thuật toán băm kiểm tra mật khẩu (Bcrypt) và ký số JSON Web Token (JWT). Đây là các tác vụ tiêu tốn chu kỳ tính toán của CPU (CPU-bound) thay vì thuần I/O. Do Node.js vận hành trên một luồng chính duy nhất (Single-threaded Event Loop), việc dồn dập giải mã và ký token đồng thời đã chiếm dụng luồng chính trong tích tắc, làm chậm các lượt request xác thực tiếp theo.

3. **Nút thắt Cạn kiệt Cổng tạm thời trên Máy phát tải**

   * Hiện tượng quan sát: Trong bài kiểm thử JMeter với 500 Threads trên máy tính cá nhân (chạy song song cả JMeter và Backend SUT), tỷ lệ lỗi mạng tăng vọt lên 77.96%, chủ yếu là lỗi Connection reset hoặc Socket hang up.

   * Nguyên nhân kỹ thuật: Với thông lượng đẩy lên > 600 req/s trên dải IP loopback (localhost), hệ điều hành Windows nhanh chóng sử dụng hết toàn bộ dải cổng tạm thời (khoảng 16,384 cổng từ 49152 đến 65535). Các kết nối TCP sau khi ngắt vẫn bị giữ ở trạng thái TIME_WAIT (mặc định 120 giây) để đảm bảo không thất lạc gói tin. Khi không còn cổng khả dụng để mở socket mới, hệ điều hành lập tức từ chối kết nối, tạo ra lỗi giả mạo từ phía client kiểm thử chứ không phản ánh đúng năng lực thật của SUT.

## 7.3. Case Study Thực tế: Sự cố Cụm Cơ sở Dữ liệu MySQL tại GitHub (Tháng 02/2020) <a id="7-3-case-study-thực-tế:-sự-cố-cụm-cơ-sở-dữ-liệu-mysql-tại-github-tháng-02/2020"></a>

Để có cái nhìn toàn diện từ thực nghiệm môi trường học tập đến môi trường sản xuất quy mô lớn (Production), nhóm tiến hành phân tích sự cố hiệu năng kinh điển của GitHub.com diễn ra vào tháng 02/2020:

* Bối cảnh hệ thống: Cụm cơ sở dữ liệu mysql1 là cụm lưu trữ dữ liệu trung tâm của GitHub, chứa các bảng metadata nghiệp vụ quan trọng nhất (thông tin người dùng, tổ chức, quyền truy cập kho mã nguồn).

* Diễn biến sự cố: Trong tháng 02/2020, GitHub trải qua 4 đợt gián đoạn dịch vụ liên tiếp, gây suy giảm hiệu năng nghiêm trọng trong tổng thời gian 8 giờ 14 phút:

  * Đợt 1 (14/02): Suy giảm 123 phút do truy vấn tốn tài nguyên gửi dồn dập tới máy chủ chính (Primary host).

  * Đợt 2 (19/02): Suy giảm 140 phút do giới hạn kết nối và file descriptor trên tầng proxy.

  * Đợt 3 (20/02): Tái diễn trong 43 phút do các công việc bảo trì chạy ngầm gây áp lực lên tầng ghi.

  * Đợt 4 (25/02): Đợt nghiêm trọng nhất (188 phút) do thay đổi mô hình truy vấn kết hợp quá tải bộ định tuyến ProxySQL.

* Chuỗi phản ứng dây chuyền gây sập hệ thống

  * Nút thắt tải nặng (Heavy Workload Burst): Một số tính năng mới và các tác vụ nền gửi các truy vấn nặng về mặt I/O tới cụm cơ sở dữ liệu chính.

  * Quá tải tầng Trung gian (ProxySQL Contention): GitHub sử dụng ProxySQL để điều phối kết nối. Khi các truy vấn trên database chính bị chậm, các kết nối từ Application Server tới ProxySQL bị giữ mở lâu hơn bình thường, dẫn tới bão hòa toàn bộ hồ kết nối.

  * Cạn kiệt giới hạn Tài nguyên Vận hành (File Descriptor Exhaustion): Số lượng kết nối mở chạm ngưỡng trần max_connections và giới hạn File Descriptor của hệ điều hành, khiến ProxySQL không thể tiếp nhận thêm kết nối mới và bắt đầu từ chối dịch vụ hàng loạt.

  * Hiệu ứng tuyết lở (Avalanche Effect): Khi người dùng thấy trang web quay chậm hoặc báo lỗi, họ liên tục tải lại trang (Refresh / F5), tạo ra lượng request tăng vọt gấp nhiều lần, đẩy cụm mysql1 vào trạng thái tê liệt hoàn toàn.

## 7.4. Đối chiếu So sánh giữa Thực nghiệm EShop và Sự cố GitHub <a id="7-4-đối-chiếu-so-sánh-giữa-thực-nghiệm-eshop-và-sự-cố-github"></a>

Có sự tương đồng sâu sắc giữa nút thắt ghi đơn luồng trên ứng dụng thí nghiệm EShop và sự cố cụm cơ sở dữ liệu tại GitHub:

* Bản chất Nút thắt

  * EShop: Khóa ghi đơn luồng tệp SQLite (SQLITE_BUSY: database is locked).

  * GitHub: Nghẽn tranh chấp ghi/đọc trên cụm cơ sở dữ liệu MySQL chính (mysql1).

* Vị trí tích tụ hàng đợi:

  * EShop: Hàng đợi I/O trong thư viện sqlite3 của Node.js.

  * GitHub: Hàng đợi kết nối tại tầng trung gian ProxySQL và hàng đợi I/O của MySQL.

* Triệu chứng biểu hiện

  * EShop: Đuôi trễ P99 của API Checkout tăng lên 20.90 ms và Max đạt 36.41 ms; JMeter báo lỗi 77.96% do socket bị từ chối.

  * GitHub: Độ trễ phản hồi toàn site tăng vọt; người dùng nhận trang báo lỗi HTTP 500 / Unicorn error.

* Cơ chế suy thoái:

  * EShop: Ghi dồn dập lúc Flash Sale làm bão hòa khả năng tuần tự hóa của tệp cơ sở dữ liệu cục bộ.

  * GitHub: Truy vấn nặng làm nghẽn kết nối, cạn kiệt File Descriptor gây sập dây chuyền (Cascading Failure).

* Phương thức phát hiện

  * EShop: Kiểm thử tải Spike Test (tăng từ 50 lên 500 VUs) bằng k6 và JMeter.

  * GitHub: Giám sát chỉ số APM theo thời gian thực (Telemetry, Datadog) và điều tra phân tích sau sự cố (Post-mortem).

## 7.5. Giải pháp Cải tiến Kiến trúc & Bài học Thực tiễn <a id="7-5-giải-pháp-cải-tiến-kiến-trúc-&-bài-học-thực-tiễn"></a>

Từ những phát hiện qua thực nghiệm EShop và bài học kinh nghiệm từ sự cố GitHub, nhóm đề xuất 4 giải pháp cải tiến kiến trúc mang tính sống còn cho các hệ thống thương mại điện tử hiện đại:

1. **Tách biệt Luồng Đọc/Ghi & Bộ nhớ đệm (Read/Write Splitting & Caching Layer)**

   * Vấn đề: Trong EShop, thao tác đọc chiếm tới 83.6% tải và cùng cạnh tranh tài nguyên I/O đĩa cứng với thao tác ghi đơn hàng.

   * Giải pháp:

     * Áp dụng mô hình Cache-Aside Pattern sử dụng Redis để lưu trữ bộ nhớ đệm cho danh mục sản phẩm (GET /api/products) và chi tiết sản phẩm.

     * Khi có yêu cầu đọc, hệ thống truy vấn thẳng từ RAM của Redis (độ trễ < 1 ms), chỉ truy xuất cơ sở dữ liệu khi bị Cache Miss. Giải pháp này giúp giải phóng hoàn toàn 80% - 90% áp lực I/O khỏi database chính.

2. **Bất đồng bộ hóa Giao dịch qua Hàng đợi Tin nhắn**

   * Vấn đề: API Checkout hiện tại xử lý đồng bộ (Synchronous): người dùng gửi request → khóa DB → ghi giỏ hàng → tạo đơn → trừ kho → trả về phản hồi. Khi có đột biến tải, cơ chế này gây nghẽn khóa tức thì.

   * Giải pháp 

     * Áp dụng mô hình Hàng đợi Tin nhắn (Message Queue) sử dụng RabbitMQ, Apache Kafka hoặc BullMQ (dựa trên Redis).

     * Khi người dùng nhấn thanh toán, API /api/checkout chỉ làm nhiệm vụ xác thực nhanh, đẩy một sự kiện (OrderCreatedEvent) vào hàng đợi và trả về ngay mã trạng thái HTTP 202 Accepted (kèm mã theo dõi đơn hàng).

     * Các tiến trình xử lý ngầm (Worker Processes) phía sau sẽ rút tuần tự từng đơn hàng từ hàng đợi và ghi vào cơ sở dữ liệu với tốc độ ổn định mà máy chủ chịu đựng được. Giải pháp này triệt tiêu hoàn toàn hiện tượng nghẽn khóa ghi đột biến trong các khung giờ Flash Sale.

3. **Nâng cấp Hệ Quản trị Cơ sở Dữ liệu & Quản lý Kết nối**

   * Vấn đề: SQLite chỉ là cơ sở dữ liệu nhúng dành cho môi trường phát triển/lab cá nhân, không hỗ trợ đa tiến trình ghi đồng thời.

   * Giải pháp:

     * Di chuyển toàn bộ dữ liệu từ SQLite sang các hệ quản trị RDBMS cấp doanh nghiệp như PostgreSQL hoặc MySQL. Các hệ quản trị này hỗ trợ cơ chế điều khiển đồng thời đa phiên bản (MVCC - Multi-Version Concurrency Control), cho phép nhiều người dùng cùng ghi đồng thời trên các dòng dữ liệu khác nhau mà không khóa toàn bộ bảng hay tệp.

     * Tích hợp công cụ quản lý hồ kết nối chuyên dụng (Connection Pooler như PgBouncer hoặc HikariCP), duy trì số lượng kết nối tối ưu (ví dụ: 20-50 kết nối cố định) thay vì mở/đóng kết nối liên tục theo từng request.

     * Học tập kinh nghiệm của GitHub: Triển khai phân vùng dữ liệu (Data Partitioning / Sharding) khi quy mô đơn hàng tăng trưởng, giúp phân tán tải ghi đều ra nhiều ổ đĩa vật lý khác nhau.

4. **Bài học về Thực thi Kiểm thử Hiệu năng Chuẩn mực**

   * Phân tách Môi trường Máy phát tải (Decoupled Load Testing): Tuyệt đối không chạy công cụ phát tải (k6/JMeter) trên cùng một máy chủ vật lý đang chạy ứng dụng Backend và Cơ sở dữ liệu khi kiểm thử ở quy mô > 200 VUs, nhằm tránh hiện tượng cạn kiệt cổng mạng (TIME_WAIT) và méo mó số liệu đo lường do tranh chấp CPU.

   * Cảnh giác với "Bẫy Thành công Giả mạo": Luôn nhúng các điểm kiểm tra nội dung sâu (Deep Assertions) và chuyển đổi linh hoạt giữa mô hình vòng lặp đóng (Closed Loop) sang mô hình tốc độ đến cố định (Arrival-rate / Open Model) để phát hiện chính xác hiện tượng bỏ sót hàng đợi (Coordinated Omission).

   * Chủ động dịch chuyển Kiểm thử sang Trái (Shift-Left Performance Testing): Không để đến giai đoạn nghiệm thu cuối cùng mới đo tải. Cần nhúng các kịch bản kiểm thử tải tự động (dưới dạng mã nguồn Code-as-Test như Grafana k6) trực tiếp vào đường ống CI/CD để phát hiện sớm các điểm nghẽn hiệu năng ngay từ từng bản commit mã nguồn.

# VIII. Đóng góp của AI & Tổng kết <a id="viii-đóng-góp-của-ai-&-tổng-kết"></a>

## 8.1. Phạm vi sử dụng AI <a id="8-1-phạm-vi-sử-dụng-ai"></a>

### 8.1.1 Chuyển đổi và sinh kịch bản tải <a id="8-1-1-chuyển-đổi-và-sinh-kịch-bản-tải"></a>

AI hỗ trợ phân tích cấu trúc HTTP request từ tệp `eshop_session.har` và tài liệu API EShop, gồm phương thức, endpoint, header, payload và dữ liệu cần truyền giữa các bước. Những thông tin này được dùng để xây dựng bản nháp kịch bản tải, sau đó điều chỉnh số người dùng ảo, thời lượng, trọng số tác vụ và thời gian nghỉ theo yêu cầu thực nghiệm. Trong phạm vi seminar, kịch bản được triển khai bằng JavaScript trên Grafana k6, XML Test Plan trên Apache JMeter và Python trên Locust. 

**Kiểm chứng và hiệu chỉnh:** Đối chiếu request với handler backend, thay token cố định bằng JWT lấy từ phản hồi đăng nhập và kiểm tra payload trước khi chạy Smoke. Ví dụ, bản k6 ban đầu dùng `shippingAddress` được sửa thành `shipping_address` và bổ sung `total_amount`. Các API không xuất hiện trong HAR phải được bổ sung từ đặc tả hoặc mã nguồn, không suy đoán chỉ từ tên endpoint.

### 8.1.2 Thiết kế dữ liệu kiểm thử tải <a id="8-1-2-thiết-kế-dữ-liệu-kiểm-thử-tải"></a>

AI hỗ trợ thiết kế dữ liệu tài khoản thử nghiệm và cách đọc CSV để tham số hóa thông tin đăng nhập trong các kịch bản tải. Nhóm triển khai nội dung này trên cả ba công cụ:

- Grafana k6: Script seed tạo tài khoản trong database và xuất CSV. Các kịch bản đọc dữ liệu bằng `SharedArray`, chọn tài khoản theo chỉ số VU.

- Apache JMeter: Dùng `CSV Data Set Config` để đọc email, mật khẩu và ID; truyền dữ liệu vào request đăng nhập và trích xuất JWT cho các bước tiếp theo.

- Locust: Script seed chuẩn bị tài khoản và xuất CSV. Hàm `account_pool()` loại email trùng, kiểm tra đủ dữ liệu và cấp tài khoản qua hàng đợi cho các VU trong cùng một tiến trình.

**Kiểm chứng và hiệu chỉnh:** Đã đối chiếu CSV với bản sao database hiện tại và kiểm tra API đăng nhập: cả 501 bộ thông tin đăng nhập khác nhau đều thành công. Tuy nhiên, CSV k6 và JMeter mỗi tệp có 500/601 dòng không khớp ID người dùng trả về khi đăng nhập. Mô phỏng đúng phép cấp dòng của k6 cho 500 VU chỉ thu được 400 email khác nhau. Chạy JMeter với một thread, hai vòng lặp xác nhận vòng thứ hai dùng CSV ID = 3 trong khi JWT vẫn thuộc ID = 2. Thử trực tiếp hàm `account_pool()` của Locust cấp đủ 500 email khác nhau, từ chối yêu cầu 501 tài khoản; hai pool độc lập vẫn trùng toàn bộ 500 email nên chưa bảo đảm cách ly giữa các worker. Như vậy, đã xác nhận các vấn đề dữ liệu và cấp tài khoản; cần sửa seed/CSV và cơ chế giữ tài khoản của JMeter trước khi kết luận dữ liệu tải đã độc lập. Kiểm chứng này không phải một lần chạy tải đầy đủ và không thay đổi database gốc.

### 8.1.3 Thiết lập tiêu chuẩn kiểm định <a id="8-1-3-thiết-lập-tiêu-chuẩn-kiểm-định"></a>

AI hỗ trợ đề xuất các điều kiện kiểm tra phản hồi nhằm hạn chế trường hợp request trả HTTP 200 nhưng dữ liệu không đáp ứng yêu cầu. Các checkpoint gồm JSON hợp lệ, token đăng nhập không rỗng, ID sản phẩm đúng, giá hợp lệ và orderId sau checkout. Trong Locust, hàm `checked()` sử dụng `catch_response=True` để đánh dấu request thất bại khi điều kiện kiểm tra không đạt.

Test oracle được xác định từ hành vi mong đợi và đặc tả của SUT, sau đó đối chiếu với dữ liệu thực tế. Ví dụ, API detail có thể trả giá dạng chuỗi số; checkpoint được hiệu chỉnh để chấp nhận giá chuyển được thành số dương hữu hạn, đồng thời từ chối bool, NaN, vô hạn và giá không hợp lệ.

**Kiểm chứng và giới hạn:** Chạy trường hợp hợp lệ và trường hợp sai có chủ đích để xác nhận checkpoint phát hiện lỗi. Checkpoint orderId hiện chỉ xác nhận phản hồi có ID hợp lệ, chưa chứng minh đơn hàng đã lưu đúng mọi trường hoặc toàn bộ giao dịch mua hàng thành công. Ngưỡng P95 và tỷ lệ lỗi được đánh giá trên tập request của bài chạy; không dùng thời gian của một request đơn lẻ để kết luận P95 đạt hay không đạt.

Minh chứng: Các biểu thức `check()` và thresholds trong k6, hàm `checked()`, `valid_price()` và validator trong Locust, cùng CSV/HTML thể hiện failures.

### 8.1.4 Phân tích kết quả và giám sát tài nguyên <a id="8-1-4-phân-tích-kết-quả-và-giám-sát-tài-nguyên"></a>

AI hỗ trợ xây dựng và hiệu chỉnh script giám sát CPU, RAM của tiến trình Node.js trong quá trình kiểm thử hiệu năng EShop bằng Apache JMeter, Grafana k6 và Locust.

Đối với JMeter, nhóm có thể sử dụng PerfMon Metrics Collector kết hợp ServerAgent để theo dõi tài nguyên. Với k6 và Locust, nhóm sử dụng script Python độc lập để thu thập CPU, RAM và xuất dữ liệu CSV. Cách giám sát độc lập này cũng có thể áp dụng thống nhất cho cả ba công cụ.

AI còn hỗ trợ đề xuất phương pháp đối chiếu mức sử dụng tài nguyên với số lượng người dùng ảo (VU), thông lượng (RPS), thời gian phản hồi P95 và tỷ lệ lỗi nhằm phân tích những dấu hiệu bất thường khi tăng tải. 

**Kiểm chứng và hiệu chỉnh:** Nhóm cần kiểm tra PID của backend, đơn vị đo CPU/RAM và thời gian thu thập dữ liệu. Các nhận định về nguyên nhân gây nghẽn hệ thống phải được đối chiếu với kết quả kiểm thử và log thực tế trước khi đưa ra kết luận.

## 8.2. Quy trình sử dụng và kiểm chứng đầu ra AI <a id="8-2-quy-trình-sử-dụng-và-kiểm-chứng-đầu-ra-ai"></a>

Quy trình áp dụng cho phần k6, JMeter, Locust gồm năm bước:

1. Cung cấp ngữ cảnh: xác định backend Node.js + SQLite, API thực tế, cấu hình local, dữ liệu tài khoản, workload và chỉ số cần theo dõi. 

2. Nhận bản nháp: AI đề xuất script, cấu trúc file hoặc hướng dẫn. Phiên bản đầu được lưu để còn đối chiếu những lỗi đã phát hiện.

3. Rà soát tĩnh: kiểm tra endpoint, payload, JWT, tài khoản CSV, checkpoints, thời gian nghỉ và cấu hình tải. Kiểm tra cú pháp hoặc nạp được lớp người dùng chỉ chứng minh một phần, chưa xác nhận kịch bản chạy đúng nghiệp vụ.

4. Thực thi và kiểm tra kết quả: chạy Smoke trước, sau đó mới dùng Baseline, Spike và Endurance. Đối chiếu số request, failures, thời lượng và tải thực tế. Nếu phân tích CPU/RAM, cần dữ liệu giám sát cùng khoảng thời gian, đúng tiến trình và đơn vị.

5. Hiệu chỉnh và ghi nhận: lưu mã nguồn, kết quả, lý do sửa và giới hạn của phép đo. Sinh viên quyết định đánh giá cuối cùng sau khi xem minh chứng; một nhãn VALID có sẵn trong log không tự thay thế bước review.

Quy trình có thể tái sử dụng cho SUT khác bằng cách thay đặc tả API, dữ liệu thử và workload, nhưng phải kiểm tra lại các giả định. Không tái sử dụng nguyên kết luận hiệu năng của EShop cho hệ thống khác.

## 8.3. Tổng kết <a id="8-3-tổng-kết"></a>

Trong quá trình thực hiện seminar Performance Testing, nhóm đã sử dụng AI để hỗ trợ xây dựng và hoàn thiện các kịch bản kiểm thử hiệu năng trên ba công cụ Grafana k6, Apache JMeter và Locust. AI hỗ trợ phân tích HTTP request, đề xuất mã kiểm thử, thiết kế dữ liệu đầu vào, xây dựng các điều kiện kiểm tra kết quả và hỗ trợ phân tích số liệu hiệu năng.

Việc ứng dụng AI giúp nhóm tiết kiệm thời gian tìm hiểu công cụ, xây dựng kịch bản và xử lý các vấn đề kỹ thuật trong quá trình thực hành. Tuy nhiên, kết quả kiểm chứng cũng cho thấy mã nguồn và các đề xuất do AI hỗ trợ vẫn có thể tồn tại sai sót, đặc biệt trong việc quản lý tài khoản kiểm thử, duy trì trạng thái đăng nhập và xác định điều kiện kiểm tra nghiệp vụ.

Đối với các vấn đề đã phát hiện, nhóm ghi nhận kết quả kiểm chứng, xác định nguyên nhân và đề xuất hướng hiệu chỉnh. Những hạn chế chưa được khắc phục hoặc chưa có đủ dữ liệu thực nghiệm được trình bày rõ, tránh đưa ra kết luận vượt quá phạm vi kiểm thử.

Qua quá trình thực hiện, nhóm nhận thấy AI phù hợp với vai trò công cụ hỗ trợ học tập, lập trình và phân tích. Để sử dụng hiệu quả, sinh viên cần hiểu yêu cầu kiểm thử, đối chiếu kết quả AI với mã nguồn hệ thống, thực nghiệm trên môi trường thực tế và lưu lại minh chứng cho từng bước. Nhóm chịu trách nhiệm rà soát, hiệu chỉnh và đánh giá toàn bộ nội dung được AI hỗ trợ trước khi sử dụng trong báo cáo. 

# IX. Tài liệu tham khảo <a id="ix-tài-liệu-tham-khảo"></a>

1. [Grafana k6 Documentation: Architecture, Scenarios, Executors & Thresholds](https://grafana.com/docs/k6/latest/)

2. [Apache JMeter User Manual: Component Reference & Best Practices](https://jmeter.apache.org/usermanual/)

3. [Locust Documentation: Writing a locustfile and Distributed Load Generation](https://docs.locust.io/)






[image1]: <data:image/png;base64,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>
[image2]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAjUAAAC0CAYAAABsZt3MAAAhcklEQVR4Xu3d3+9cdZ3Hcf8MhQuJAuWXu6xIQGSFloAtwsKW0sUIqLCoJX67lNQfuwEtGALdSLRmjRUbIta4rDYKaxQb08qqpLE0NE2qvWmyF95s3Itdr9YrZ/M65DW+530+58yZ8/3O9zvf0+fFo3POZz7nc37Ndz6v+ZzpnLe89a1vHbV529veVisDAABYNG/JBeeff/7okksuGV122WWjiy66aPTOd74TAABgTVx44YWjDRs2jC699NLRO97xjlqQaQ01CjRqIDcKAACwlpRRLrjgglqYqYUaBRmloNwAAADAolBeUbg577zzyqFG35sh0AAAgPXAV5SKoUbXqvICAAAAi0rBRt8Dngg1Gr7hC8EAAGC9yZeh3vL2t7+9VgkAAGC1XXXVVRPy85m+OqMcMw41F198ca0SAABAVw888EDFYUTT+/btq9Vr88QTT0zMq50XXnihVi/SlSblmHGo0dBNrmQPPfRQrWze7r333mo4KZcDAIDFlAOJOOTk8ialNqaFGv9PqHGoufzyy2uVFpk2/o477qiVAwCA1bdr167qUSFGIUQjNDfddFNVVgoqWVvdaaFGlGMINQAAYNl8mUkBxCMzDiiloJKtWqiJl5/e9a53VYHCZTt37qzKNL1x48Zq+q677hrX02Uk19OjyhxIHn300apM9VWmeV9y8nLymc98ZjztZQg1AAAshvi9l/gdGpdt3bq1tky2JqHGFCgULBRWFGZUFoNIXNb1YnlczhxYcltx/Z4m1AAAsDgcRhRqdCnKl6H0WAoq2aqHmmuuuWYcNhxqVLZjx44qoLiewonrOdR42qMuWsYjPBaDTww1pWlCDQAAi8P/2ymXd+VQo3YUbKIuIz0zhxpfXlKQiZeKHGgcUnxJSvUcam699daJNkqXn5pCTbz81FQHAACsLQUSj9QoiEjX//lUCjOlUZsmM4caUcDQvIOIyhRS8miK6znUKMCoLIYSBRuVecSlKbC4PYmjO2qT0RoAABaHwonCjIKNeASmC9XNcp0mnUNN/j7MamNEBgAAtOkcakpfFF5NhBoAANCmc6gBAABYZIQaAAAwCIQaAAAwCIQaAAAwCLVQAwAAsF4xUgMAANY9Qg0AABgEQg0AABgEQg0AABgEQg0AABgEQg0AABgEQg0AABgEQg0AABgEQg0AABgEQg0AABgEQg0AABgEQg0AABgEQg0AABiEZYWaS67YMLpx27UTZZpXea7b5C+uvmx0/1O31crttk/eOPq7f9pcK5+1ziLSfufj18Xff/lva2VdfeJf7hpdc/Nf1cpnkdffdPy1rlJ5m7bXQhMto23I5QCAc8uyQk0OMJpu65TcGapTdSe0SKFG2//wN+6u5I57JWhf3b7mFzHU6DltZy6P8vqbjn+XUKNldTy8zrbXQpO+oWba6xUAsL70DjXq/D72z3dMlKkDa+pc1IHcufOm8aPrqkOLHZ+mY8fvDlPzTQGgVEfbp07V7Yiei21n2jZvv6fd8cVlcjhRPe9L0zZK7uDV7uaP/fVEp+5t1La7nsu8bQ4VXm9p/aX917yW9bo+vOfWcdsqi/slTeGntP58/D3f9HpwO3kdPtbe7tLxj+HToVjr0bT3T+3GdrxNenRwi/vatp0AgPWhd6gpBRiFnKZP+b5Udf1t76k68hxkPO1OSHXVljtrlanzKl3aKtVR5xbb0HMKU7Ht3E4MNaLtsvicP92rDbUV1x9DQ+S6sUztKGjEth0YvI16jAHHdVQ/hou8/tL+SzxHpfV3HalpWn88R6XXSFQ6n/n8tx3/2E7cHvF03P8cahyYYlsAgPVrWaEmzquTyJ+6S8+7I2sKNTEw+DKVn28KTaU6uU2v05/MS9taCjUe7RC3Ez/hu+P2+hwmcttNoSaObOgxtq3nSu15vZ4vrb+0/5rOoSavv0uoaVt/bN/HJi9vpVCTz3/p+Ocgovl8Tkv7n/ex1BYAYP3qFWrUEcbOqEvnoE4kdpaxfu6AXH85oUadYRztiG2rbluo8f74MW6fxBGBvP5SR20ehRAHvBwq8qhMHoEQzbvDd528/tL+y7RQk+uXtK1/1lDjc+JRtHz+uxx/1fE2+Nh72/L517xHs1SW2wYArF+9Qk3uCNT55O/XZHkEwB1aHPFwuR6XG2rip3zXU2em+W27b24MNXl7HGxU5g5a7cfRFJV7vinQiOq6nuZLoSLW8b66fa/fnbpHZErrL+2/67jt0vpjvdIxalp/Pv4+1nG7s3hsY9DSo8/htOPv/dBzDnNaTlzH61M9Pa/Ln16f22raRgDA+tEr1KwXDkW5fKXFTn0trPX6AQBYBISaFbDWoWKt1w8AwCIYdKgBAADnDkINAAAYBEINAAAYBEINAAAYBEINAAAYBEINAAAYBEINAAAYhDUPNVse+9da2TS3vvRftbIubvvJ/9TKurj5+Tdq7dzxH6NKrrvSnn3td6OP7z0wUXbNps21Ms2rPC8/D5s2XTfau3dnrfyVV16ZmD/27KdH2za9bzy/8eEvjbYf+G1lwxVXVmV6VLnr+Lje/rP/G5dd9eFdoy3f+8+JedfT9LX/8KXxvOpd8p7ratt2xaa/qerFadXN5zGuJ4rbaDvuvGV05eWX1srb5GMimr/+qjePR/bS53dU68nl07z6zK5aWRelbVFZn22IPnvwZ6OnDv+mVj6NXv9aNpdPk/9GtO4DZ/9UuXn7R2v1p+mz7XLP7idnXp/+jm644YZauemY5LJZaPnVeq9ok8+R5OMct7XPdvc5/l3kc7R///7Wc4bVQ6jpIIcar98daq6/ktZzqMm2fvXY6INP/nD07lu2j8suv/r9E/MOFTfsfWkcTjT9ge/8dlwnn0cHlLy+qCnU6FHzWkdcf1Z6nb6w+4FaWR9PP/jnWzlkixBqVsIihBqv/2un/jBzR9dn26VPp6oOMpdFhJp6W036HP8u9F63devWibJp5w2ro1eo0adWdUZx/van3+zQ/Jzmt3395MQn8TuffbXWVqmziNTh5E5M8yp35ySu40/q6qRKy8Vy1XXn6eDiTk1tK7RouinUaL0ONnn9WsYd5XLoD/kbZ/5Y/TH7zb30ZpBDjd64JS6Xvfbac6MzZ75bTR8+vK96PHXq29WjQsvu3fePDh58YvyclULNnj17pn5S0QiNXhfxtdMWavSo46vjrWPskOPz72WWG2piOG1qJ79OFWgcRhQEHr/vzmpaIUSjNwoVCgeajqHlp19cqoWGGI60fHxO8xrdie04sCjsqC3JIUbz2i4tq3kt67Y1rWW0LR41ivuSt68PveZiZ6J5jZJ4Wq9LBxbV8+s5d9iuo9eyyzytZdRpxeDvTjH/jeRQo+ce+/4vq3XH9buO5uP2x842r//Rb75cPca/Ndfp06lO6xx9HL2N3re4fu1brKNHb5PDgY913H+PZGm7Re2W3j/0nqTnc7nl9Xc5R16/HuNrJIca74frdDn+pWMUA7OeU919r/9+YnualEJN/lB37Nix0dLSUm1ZzFevUKNP3Hn+2rvfPHkKMZpW5+Uydwh5ufhcE3VuuaOJIzV6XgHCnZKeUyelji+PoqgsdohxWstpukuo8eUnB5nS+lWWtzs7fvz46PTp05WjR4+ONm7cWKvT9c1A8zHU6I/Tbzr5048p1DicaPree2+vQoyf17Q46Fgp1Ex7IxYFGAWb+DpQoIkhx5eDfGx9fuP5iPU0rWPv+XyurCnU5EtdTecsB/IYCHK5A4PLYmjJoUZhJY7E5HASR2rcjgOIl42BJbajQONlNe9pLzfPUBNDiKjz8OvQHc3en58dv2Zj4IjL6fW/599PTAT62MlqusvfSAw1pU/8btOdWv6bie3m9ZfquXzWUKMPBvqAkMujGEYc6ryOvG+xjo+H6+j4u563W2FFjz5+Kvf6+iitv+kcxed83HzJULzdXsZtl5bPx790jOJ+aVp1vf/TKMDk83To0KFaPay+XqEmv8HHUKMOqinUWBzpyc9l7tRiWQ41/sSd68ROUBxqPApQCjhdQo3X71Ge0vqt7RLVIocaBZcYcLZv3zLxXJ9QIz73fm3kUOPjr+Oq46bA0fZ9GQfKpjBibk/TPrc+b+LXQVM7HomUHEQUNhwqZg01+RJWDidtocY0n9tRiInbFUON1j/vUJM/8ZZCTe6AJXegmteyDjsxVHi6y99IDDWmDsx13KYe3ZnHuqVQ42ltm8uaOtXYVps+oUbHOq/Dx6sUKkqdem47Uxv5PadN2/qbzlF8rvQa0fTmez9RW6bL8S8do6Z9dTv5tRkdOXKkNgpDqFkMvUKNgoi/6On5ePlJz7WFGpW7I3P9vA5T5xM/SUsONaVLTaWREtWJ7Tng+HKVyxxUHGpcJ6/fn/hL67c4QtBH6c0gT4v+eOOnFoea/GZ04sSJ8ZumQ00MLPHyk8q9XA45+ZJUl8tPonMvvuTUdPnJQSMGmdt+8r8TQVXP69h3CTXicJrDaDz/Te3E13D+grDCg8TLTg41+Uu2MdTouRh+pMtIjS8pWbzMFNvR9jjUxICjAONt9UiPQ40DT2yrJL6OSnKnUAo1sTOy0kiNl3V78fKPO75SGMnT+W9G7fjvw9tRdYAn/nvibym3ldeveU1rGdfTNvk5d6b6+9AlidhuybQPCDnUaD7vm+uo3NvlaQeFfKzjcpnWFd9Hpl1+yuvvco7ifFOoKW13l+PfdoxKtK1toabL5adpfyOYj16hBosvjtQ0iSM1KyH/UWcKrzHASA41iyqGmhxESrrWKV3CWg/UOQ/1DTsHrZW0EqEGa68UavJ5G/LfyCIj1AzUWoQa/ZHnIdku9IXylQw2Gs3xJSvzSMys/N/Q4yWyLrqEGiwWfdrv+p2KeVKHqU/5uRyLIYcVve9N+0CH1UOoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg7AioebgwSdGhw/vq5VP89prz1XL5vJDhw5Vcrnte/33tbIuvnbqD7WyLp46/JtaOwfO/qmS666EX/ziF6OtW7fWygEAQLOFDDXTOvW1DjVe/z27nxx9fO+BWv3lagt0AACgrFeoURDZvn3LxPzZs98bT2/adF0VckTTDi4KMbEdh5pTp749LltaWpoINDdv/2gtjGhe5aJQIa7z7Gu/G12zafPoswd/Vlwulquu5lXfwUVlXq9Ci6abQo3W62CT169l1HZcritCDQAAs+sVamIIkThSs3v3/VXgOXPmu1XQEYUXhZtSqNHzWsZl+/fvH91www3jeYWDplAhCg4KEr4c9I0zf6yChkKGQ4np+diWA4jbVJDpGmpi2CqtX+26PC47zYkTJ2plAABgul6h5vXXn5+YL4Ua1YmjOVIKNXmkZs+ePROhRqGlFCri8woP+TKQ6uRQoxDi0RrPK5zE6a6hxut2eMnrtz6XqBTschkAAGjXK9SIR2H27t1ZDDUemVEdX35SuZfTtEON6mpkR8sq0OROXcFAIx4eWcmhxo+xjsoURlTmUOGRFc3rOY+2xNEUL/PoN18ehxq1F0d54vrdZl6/280jNRqJyfuXcfkJAIDZ9Q418zTti8Lr2bFjx6rRqFweEWoAAJjdQoYajda88sortfJzhUIN360BAGA2CxlqAAAAZkWoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAg0CoAQAAgzDXUHPl5ZeOXtj9QK3cXvr8jtGOO2+plU/z6jO7amVYe33PS741RqQfYTyXf7MIANDd3EPN0w/ePZ6PnZ7CzGqHmm2b3je6/qora+Wz0nZPmxatK+6fA56OSdN2lPatLRia1qPjnctnpXWpHe+L5kXb63Ppbcz7kfe/i9JtMUq61Ik2PvylWtlK0e0zfM+wJrpVxqz3/JqnZ577QuW2uzaPDv3qW1XZcz/4ckVlek5lfs51czsAsMjmGmqy3Olp/vH77hy9se9z485RnbPmjz376XE9Pacy1VeH605VISV2vqqjMs3/9ItL42l3vnre/FwfTUEm719TqMnlUQ4wcZvj8i7TvI6V53Vs9Hzefz/G5dqoro+12/Hx77IfojuW+95cTfIoje6r5ftm+R5ecuTIkdqybS6/+v2jLY/9a6080r28fM+upgAS77auICO+p5f4/mBux/Oxjp6LN2Z1KIr3Hov7Om8KMnpUgHlw6b5q+uDh/aPrb3zv+DkFmt1PLtWWBYBFtmqhJo/aSBypiaMYrq/nNJ/DgjpadeReVvOedpulTn2lRmpi0OgTajwaktv1Mg4nebkS71seqSntfwyKbbSc62qfPrJlY7U9avO+zTeOg6fabdu2aUq3w1AQ8nQMRG33w1J42X7gt5VtXz85evct2yeeU8DJy4hChu/KrjBVGn3RNvimpdY2UuN28khNKdTE9Tc5fvz46PTp05WjR4+ONm7cOJ6Xp556avSjH/1oPH/y5MnRI488UmvHFFRe/vV3qmkFmU997qEq3Lz48wOjXY8/XD3/4zderEZqHHAAYL1YuFATA4Oe8+WPuJw6WI9IaD524MsNNR7xaRvNaAoy00JNKQg10XZ4+/P+O1Q4WLhsWqjxctPWr2PrZWLAUpsfuO7qiWOTz+ks9H0Z3bw0lsU7oEezXn4yhZqmS1Eeqcnlme/c7vkcauJojgJQ11ATl8vrnBcFGo/AKLz4cpNCzf2fvKcqc11fkgKA9WLVQo3EkQJ1sKVQk0cT4qiBqZPN3/vwtB592cQjPe54c8joqynI5LCQ15fDSRstF0NJDCwOGd4/TatuvKRW2n/L7UVxhEi0Tz6mMeh4/W0hscvlpzwC0xRq8ojONBuuuLLz5adcrpuJ5jupK4C4rgJJDCxqR1THocblrqNlFWB8ySmGotzePOgyk0doTCM1vuzkAONQo+Dj79QsLS3NfPwBYC2saqgBsnl9URgri1ADYD0g1GDN5UtQmQJN03/5xnxpxEojVxx/AOsBoQYAAAwCoQYAAAwCoQYAAAwCoQYAAAwCoQYAAAwCoQYAAAwCoQYAAAzCXENNvPlhSfxF4VnkX71dFL6tQy5v4tsW6Fd5p91gs3SbiVnlbfMtIXK9vrrsR4nv85XL+4i/sFz61eR4e41Z5BtvRrrdwyL8ON3Bg0+Mdu++v1Y+q3xPrml/x23mcW5FvzLu19osx1/3z8pl86T7kDXde8x0z7KtXz02rpfvXzaLpluCAOeKVQ01mo/3VVrtUNPl3k9deT9ie/l2DtPoDuXaptxOidfXt3OR0rJaf59zUJJvE9HVrB2fj0XpuMWOr7S/fUPNeviBwJUKNbp1Rbx9Rf47nsVyzm0OpU2hRroe/0ULNXo+BxhCDdDfXENNljs9zatjj52TRy9iQPCdq+N9nVSuN7V4/yfV8RtdvqGj27A+IwpWClV5/ZnWv3/nfaOv7PhQtc0eSdB06Q3cYp04CuH9iPd38nxuw7yNktv2+nMdbbf2V/O5I4nyKE3cRpdpXWqj1La3O59/bU9p32I4KR0jt5Vfc5luLlm6/1OUR2l0fyrdv0k3otT9nlx+5MiR2rJt1NnpE3ouj3x/Kq2r6f5QCjNnz36v4lCzffuWcdmmTddVZYcP76vmz5z5bjX/2mvPjfbu3TlRR/uZ73uV+Xz4PJbOUfx7c5nr+O/HH2pUFl87/jvXdNO5Lely/HVH81w2q9uffnNUSOdP4eODT/5wdO3dS9WIiwOM52OZAkecd5nuU+Z5BZo4atPWtupqXstrm1RGqMG5btVCjd6c8puSO7n4XLxZo94Y3fHF5TSvN0F3fFrWnZc7uxxq9Kj5Pp/Ss9xRltafl1GZA4ODiEdqSscmrkvPlY6R23Rn4fpNAcl13F5p/a7j46/2RfXaApOei+uN2xjbdviRuG9uO59/HzOVxX2Lx9nbqOl4HP06yNsadQk1+aabulGn77Qdg0bXSyCRO6RcbvEO4bohZgxRmQKNQ40CTHxOwUchxtMKPadOfbuiaYUbPaebV+pyTm47iudI57F0jvz34HMrXs7n3GFFZXEkKJ7npnNb0uX4zyPUaF4BQ+fSocJh1SM1CiIuU33VdejJYeTOZ18dB5i2ttWm6unGrb55K6EG57o1DzXuzPzG5U937vzjm5rpzTF2ajHAuM2+ocZv0H6zLcmhprT+vIw7c79ha5sczLSuvI9xXaofj188jg4GXl7b0rSPruPjUFq/9y1ur0ON97Ekb3+pk8rHLe6bj1np/OfXjeTz7+lcN2/XrNTB50tPTXcS73vTTXVITZ1R053ES2Ko0ciLR2o0//rrz088pxATyxR09DjtMk48V+LXXj7uOdQ4wJhfW6W/lRhq2s5t1uX4zyvUKGCoLIcLhxqPpHiExZeX8kiN5FCT245hSM/F+k2vI+BcsWqhRkqdWg41+Y0rdtimDk1lbk/z8ZP+ckJNF/m7M6X152VKoUZ1vW15H2PbWjaGmljXHUqfUFNafw41Kp8W8iSft3iuZwk1uZ1ShyldQk1pnbPKX5qVplCTR3QidUixM3Kn1mWkpk+oiWUKMBqR8WiMR2ZKoSZfasvi69DTpXNUCjX576JU5vI+oabt+JecPHlydPr06YrDjuflkUceqS0jfUON60R9Qk0OLoQa4M9WNdSok4wdZCnUaN51/Gbm5fxm52Fsd8xePi7jdvIbbvykmLevK21D3sa8/qwUakTLOKTlZcT74fqxzMexb6gprb8t1LR1KqofO6h8rmPb5vXr0cvm85/Pn/h512k61+5M47JZl8tP6ujjJZmmUNPlOx2ROqBpnVBTqNGds/N3X2KoUYiJIzXi79ToOc2XQo0CzbQRD5+3/L2nUp14bl0mDpw51MRz60BUOrclXY7/8ePHa2WzckB9/4NPNIYaXzbyJSKV6VxrOV9+clkMNTH45jDktvP3dTyfR/z0Gpl2LoGhWdVQg/UnhiSFn7YwOC1ArLZSp9lHl45eutSZJwUUjcLk8lnpctu079UsorU+/ovm2LFjteALDB2hBq3iSE3TCJB5dCeXrwVthy9hrIS2yzKz/E7KPOgLwHEEZrlKl9wW2VoffwCLg1ADAAAGgVADAAAGgVADAAAGgVADAAAGgVADAAAGgVADAAAGgVBzjtN/2Z72X7UBAFgP5hpq9DshTb+UK31/HM2/Irwo4i/6mvYt305B2u503UShY54/bNd2DvwrsHn/tA++GWleZlHE20DMYtrvtCzqj7zpRpu5LPPNOHP5Sin9+vFy6cahuplnLgeAbO6hJnYqMYz4J+zbOtQmfUPNSt37SeI9nkqhJuryc/1rTcfm3/7x47Vya9u/Nm3HXG3m8+9zq2Pq2yR4NGnWgNJ0H65puvyirn6Sf1qdyD95n8v78B3Cc/kiWG6o0V3P2+5EvhKef/75WpkdPDwZWJ/7wZcrt921efTMc1+oyg796lvVo+ZVntsAsHbmGmqiHHDEoxnxOXdq6ozUkUkOMf65fo+EaFmHBt/ocJ43tJQcajSaoel4fyqvLwaCtnszuV09apk4ChLb+MqOD1WPvu9Raf25Xbcdj6fnfZ+mtgAQ1+9jreXaRp2mjUrlUON7/fi+QD6vLtf2fuC6q8evG4fJaaEy+tqpP7QGgqWlpYmwonsvHTj7p2paowXucPULw22jOU18Z+Vcbh5J0Taqg8/PS1OoifekUjvaXonlmvayOhY+Hl6X5vWo/da+KqRoOq8r0vOu41AT16kyta/jqHVp++Wx7/+ymo/rbwo1cRu8jaqrdrSP2l9vb17Wtm3bNvUu3TnUaP76G9872v3kUhVm7v/kPdW0yvScgw6AxbDmocadmjsl13FHFgOLqXNTp+ZlY8Bwm6sdarz9Di2xk50l1HhfHepKbURad2n9uZ5o//fvvG9cN4aapmUs74Me8/nM9bu06VswaD7ewND7pOPxkS0bq23Veu/bfOP4/Po4q24Ovn3l2yGoM/WljxgIFH7abqComxn6poO+EaHoBoh6Lte3eAmpqYPuEmq83er4m0KNpn0pyuvyvmo51VO5Q0ST2GZbqPG+KXzkwOblpoWaHFw07f2M9TLdcVt35c7lmYLLj994cfTyr79TzSu4fOpzD1XlL/78wGjX4w9XoUZ1FGg0ipPbALB2Vi3USA4nbaHGSp/C1YG5w/N8DjjrNdQorKlTz510bCN+V2eWUKPt1ShPHtXqclzi+tWOgkbb5SqZNlIT+Rx5PXF0xm1ou6+/6i9rocZtaD6/fmZVCjWlcNE31EwbqWm6A3g0z1Cj4KERlRxkHHDyOnObbaEmfy9G63IY6RNqPN0l1EiXkRrTZaUHl+6rwoweVeZRGwcZj+DkZQGsnVUNNbEzVsdUCjX5y7Xq0HKZOjpfovCynvblCocOd/p6Tp2e17dc00KNO2OJ62wLHW4rl0nsvB144v7l9eflvVw8bt7GN8NCeRmL61cbWs+0Y6nnPQrTRvUcXFxfZdombZvPqfbTYacUakqjgVmfy0+lzrzP5SeFGY3U5PKoFGq0TXFd8XJN07J9Q01pXyWPkJw4cWJ8B2gdU61Hz7uOQ5HLSqFGdbR+L6syX5rK62+6/KR96Rpq5OjRo6ONGzfWyjMFF19icpjxpSaN0uhRgcbfqcnnCMDaWNVQg+lipxw77EWzyNu2XPP4ovB6EYPLtICASYQaYO0RahZIHGlYiUsp8+IRqFw+FIcOHarkclOY8SjFkMTRmLbLTZik14JGruJlSwBrg1ADAAAGgVADAAAGgVADAAAGgVADAAAGgVADAAAGgVADAAAGgVADAAAGoVeoKf2OR54HAABYTb1CjejXM+MPkOlnwiXXAwAAWA29Q83+/fsrsSwHHf3yKiM4AABgNaxoqNF8DDGEGgAAsFp6hxrRqEwMNrr8pBv95XoAAADz1jvUdB2p4c61AABgNaxoqMnfqdFda48dO1ZbFgAAYKX1DjU5wOT//aTnTpw4UQWbvCwAAMBK6xVqdIlJoSYGFr4QDAAA1lKvUAMAALBoCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQCDUAAGAQJkLNZZddVqsAAACwHijHjEPNxRdfXKsAAACw6JRhZBxqcgUAAID14JJLLqkex6HmvPPOG1100UW1igAAAItMoUY5Zhxq9M+GDRtqFQEAABaVBmTOP//8caAZh5oLLrhgdOGFF9YWAAAAWETxC8IToUZcIS8EAACwKDQIc+mll05cdrL/BzQV6fsn9NH1AAAAAElFTkSuQmCC>
[image3]: <data:image/png;base64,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>
[image4]: <data:image/png;base64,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>
[image5]: <data:image/png;base64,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>