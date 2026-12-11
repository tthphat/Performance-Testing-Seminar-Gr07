# Bảng Kiểm Quyền Riêng tư & Sử dụng AI Có Trách nhiệm (AI Privacy Checklist)

**Khoa Công nghệ Thông tin (FIT) — Trường Đại học Khoa học Tự nhiên (HCMUS)**  
**Môn học:** CS423 / CSC13003 – Kiểm thử Phần mềm (AI-augmented · 2026)  
**Đề tài:** Seminar T05 – Performance Testing (Nhóm 07)  
**CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0**

---

## 1. Trước khi dùng AI

- [x] Đã xác nhận Cấp độ AI cho bài Seminar này (**Cấp 4** — AI hỗ trợ sinh kịch bản/phân tích, sinh viên chịu trách nhiệm kiểm chứng, thực nghiệm và đánh giá).
- [x] Sử dụng tài khoản cá nhân của thành viên nhóm trên Antigravity IDE, Claude và OpenAI Codex (không lưu trữ hay tải lên dữ liệu cá nhân nhạy cảm).
- [x] Đã đọc và thống nhất tuân thủ Thỏa thuận sử dụng AI của môn học giữa cả 3 thành viên Nhóm 07.
- [x] Hiểu rõ các minh chứng KHÔNG được giả lập bằng AI mà phải tự thực hiện thật: ghi tệp `eshop_session.har` từ trình duyệt, chạy thực nghiệm các kịch bản tải (Smoke, Baseline, Spike, Endurance) trên hệ thống EShop SUT (`http://localhost:3000`), thu thập số liệu CPU/RAM thực tế, xuất báo cáo Dashboard HTML, lịch sử `git_commit_log` và video demo thực tế (`demo_video_link.md`).

## 2. Trong khi dùng AI

- [x] Không nhập dữ liệu cá nhân thật của người dùng (toàn bộ tài khoản trong `users.csv` như `test@eshop.com`, `user1@eshop.com`...`user500@eshop.com` và mật khẩu `Test1234!` đều là dữ liệu giả lập cục bộ phục vụ kiểm thử hiệu năng).
- [x] Không gửi khóa bí mật thực tế (production API keys, credentials thật) hay mã nguồn thương mại có bản quyền ra ngoài; chỉ làm việc trên hệ thống học thuật EShop SUT cục bộ.
- [x] Đã ghi nhận đầy đủ và nguyên văn `37` artifact (`A01`–`A37`) của cả 3 thành viên vào AI Audit Report (`[AI-02] - FIT@HCMUS - AI Audit Report_Vn.md`), phân chia rõ: Phát (`A01`–`A11`), Tuấn (`A12`–`A24`), Phú (`A25`–`A37`).

## 3. Trước khi nộp bài

- [x] Mọi artifact do AI sinh ra đều đã được nhóm rà soát và gắn nhãn trung thực trong `[AI-02]`: **`24 VALID`**, **`11 INCOMPLETE`**, **`2 INVALID`** (không che giấu các lỗi AI như sai payload `shippingAddress` trong `ai_generated_raw.js`, lỗi lệch ID CSV, hay lỗi kịch bản Gatling/Locust).
- [x] Mọi kịch bản kiểm thử (Grafana k6, Apache JMeter, Locust) và script giám sát phần cứng đều đã được đối chiếu với `eshop-sut/backend/server.js`, `api_specification.md` và thực thi trực tiếp trên `http://localhost:3000`.
- [x] Phần đánh giá đóng góp, quy trình kiểm chứng và giới hạn của AI đã được trình bày rõ trong **Mục VIII** của báo cáo chính (`report/Performance_Testing_Report.md`).
- [x] Đính kèm đầy đủ bộ hồ sơ AI trong thư mục `ai_usage/`: AI Audit Report (`[AI-02]`), AI Disclosure Form (`[AI-03]`) và AI Privacy Checklist (`[AI-05]`) cùng cam đoan trung thực.

---

## 4. Cam đoan Cuối cùng

*Trách nhiệm cuối cùng về độ chính xác, tính nguyên bản, và liêm chính của bài nộp Seminar T05 này thuộc về Nhóm 07. Mọi việc dùng AI không khai báo đều bị coi là vi phạm liêm chính học thuật.*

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
