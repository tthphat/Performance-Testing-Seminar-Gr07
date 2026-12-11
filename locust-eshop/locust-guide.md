# SỔ TAY HƯỚNG DẪN & QUY TRÌNH KIỂM THỬ HIỆU NĂNG ESHOP VỚI LOCUST

* **Môn học:** Software Testing (CS423 / CSC15003) – FIT@HCMUS
* **Chủ đề:** T05 – Performance Testing (Nhóm 07)
* **Người phụ trách Locust:** Lục Hoàng Tuấn (`23120393`)
* **Công cụ:** Locust `2.47.0` (`FastHttpUser` + `LoadTestShape` + `Master/Worker`)
* **Hệ thống kiểm thử (SUT):** EShop (`Node.js` + `Express` + `SQLite` tại `http://127.0.0.1:3000`, Giao diện Web tại `http://localhost:5173`)

---

## 📑 Mục lục (Theo đúng lộ trình 10 bước thực nghiệm & Demo)

- [0. Cấu trúc thư mục `locust-eshop/` và chức năng từng file](#0-cấu-trúc-thư-mục-locust-eshop-và-chức-năng-từng-file)
- [1. Bước 1 — Cài đặt môi trường & kiểm tra Locust](#1-bước-1--cài-đặt-môi-trường--kiểm-tra-locust)
- [2. Bước 2 — Thu thập phiên mua sắm thực tế (Record & Playback với HAR)](#2-bước-2--thu-thập-phiên-mua-sắm-thực-tế-record--playback-với-har)
- [3. Bước 3 — Chuyển HAR sang Script thô, Audit bắt lỗi & Chạy chứng minh](#3-bước-3--chuyển-har-sang-script-thô-audit-bắt-lỗi--chạy-chứng-minh)
- [4. Bước 4 — Kiến trúc kịch bản chuẩn hóa (`common.py`) & Nạp dữ liệu 4 mức `D0`–`D3`](#4-bước-4--kiến-trúc-kịch-bản-chuẩn-hóa-commonpy--nạp-dữ-liệu-4-mức-d0d3)
- [5. Bước 5 đến Bước 8 — Thực thi trọn bộ 6 kịch bản kiểm thử & Giám sát CPU/RAM](#5-bước-5-đến-bước-8--thực-thi-trọn-bộ-6-kịch-bản-kiểm-thử--giám-sát-cpuram)
- [6. Cách đọc kết quả & Đối chiếu tiêu chuẩn nghiệm thu SLO](#6-cách-đọc-kết-quả--đối-chiếu-tiêu-chuẩn-nghiệm-thu-slo)
- [7. Bước 9 — Chế độ chạy phân tán Master – Worker (Distributed Mode)](#7-bước-9--chế-độ-chạy-phân-tán-master--worker-distributed-mode)
- [8. Bước 10 — Bốn hạn chế cốt lõi, Tái hiện trực tiếp 3 Failure Modes & Xử lý lỗi](#8-bước-10--bốn-hạn-chế-cốt-lõi-tái-hiện-trực-tiếp-3-failure-modes--xử-lý-lỗi)

---

## 0. Cấu trúc thư mục `locust-eshop/` và chức năng từng file

```text
locust-eshop/
├── locust_har_raw.py          # Bản kịch bản thô sinh từ file HAR (giữ lại kèm ghi chú 5 lỗi để đối chứng Audit)
├── locust_har_fixed.py        # Bản hoàn chỉnh sau khi review & sửa 5 lỗi từ locust_har_raw.py
├── common.py                  # Lớp nền EShopUser (FastHttpUser), Preflight, chia tài khoản 1:1 & từ khóa động
├── measurement.py             # Đo theo giai đoạn (steady), tính P95/P99, chấm SLO và tự lưu HTML + JSON
├── seed_data.js               # Nạp users, sản phẩm, đơn hàng & mã STRESS50K vào SQLite theo 4 mức D0 -> D3
├── monitor_sut.ps1            # Giám sát realtime CPU (% 1 nhân), RAM và cổng TIME_WAIT của Backend cổng 3000
├── generate_charts.py         # Vẽ biểu đồ PNG tổng hợp độ trễ + CPU/RAM vào thư mục results/ của từng bài
│
├── smoke_test/
│   ├── smoke_test.py          # Kịch bản 1 (Bước 5): Smoke Test (10 VU / ~20s, profile D1)
│   └── results/               # Báo cáo HTML, JSON, CSV và log CPU/RAM của Smoke Test
├── baseline_load_test/
│   ├── baseline_load.py       # Kịch bản 2 (Bước 6): Baseline Load (50 VU / 5 phút, profile D1)
│   └── results/               # Kết quả nghiệm thu SLO và baseline_chart.png
├── volume_test/
│   ├── volume_test.py         # Kịch bản 3 (Bước 7a): Volume Sweep (100 VU qua 4 mức DB D0 -> D3)
│   └── results/               # Kết quả 4 mức dữ liệu và volume_chart.png
├── spike_test/
│   ├── spike_test.py          # Kịch bản 4 (Bước 7b): Spike Test (50 -> 500 -> 50 VU / 5 phút, profile D2)
│   └── results/               # Kết quả sốc tải + phục hồi và spike_chart.png
├── stress_test/
│   ├── stress_test.py         # Kịch bản 5 (Bước 8a): Stress Test (50 -> 1,200 VU, tìm điểm gãy & AUTO_STOP)
│   └── results/               # Kết quả bậc thang tải cùng stress_D1_chart.png & stress_D2_chart.png
├── endurance_test/
│   ├── endurance_test.py      # Kịch bản 6 (Bước 8b): Endurance Test (100 VU / 30 phút có ghi đơn, profile D1)
│   └── results/               # Kết quả ngâm tải dài hạn và endurance_chart.png
│
├── failure_demo_script/       # Bộ script tái hiện trực tiếp 3 Failure Modes (Bước 10)
│   ├── fm1_coordinated_omission.py  # Demo FM1: Cạm bẫy Closed Model (0% Fail che giấu sụt giảm RPS)
│   ├── fm2_silent_200.py            # Demo FM2: Bắt lỗi Silent HTTP 200 ({} rỗng) trên /api/products/999999
│   └── fm3_port_exhaustion.py       # Demo FM3: Tắt Keep-Alive gây nghẽn cổng TIME_WAIT ở máy phát tải
│
├── users.csv                  # Danh sách tài khoản test (tự sinh khi chạy seed_data.js)
├── keywords.csv               # Danh sách từ khóa dự phòng (tự sinh theo profile DB)
├── requirements.txt           # Các thư viện Python cần cài đặt
└── locust-guide.md            # Sổ tay hướng dẫn sử dụng & quy trình thực nghiệm (tài liệu này)
```

---

## 1. Bước 1 — Cài đặt môi trường & kiểm tra Locust

### 1.1. Yêu cầu hệ thống
* **Python 3.10+** (chạy Locust `2.47.0` và script vẽ biểu đồ `matplotlib`).
* **Node.js 18+** (chạy EShop Backend/Frontend và script nạp dữ liệu `seed_data.js`).

### 1.2. Cài đặt trên Windows / Linux / macOS qua môi trường ảo `.venv`
* **Trên Windows (PowerShell):**
  ```powershell
  Set-Location "locust-eshop"
  python -m venv .venv
  .\.venv\Scripts\python.exe -m pip install -r requirements.txt
  .\.venv\Scripts\python.exe -m locust -V
  ```
* **Trên Linux / macOS (Bash / Zsh):**
  ```bash
  cd locust-eshop
  python3 -m venv .venv
  ./.venv/bin/pip install -r requirements.txt
  ./.venv/bin/locust -V
  ```
Khi Terminal hiển thị `locust 2.47.0` nghĩa là công cụ đã sẵn sàng.

### 1.3. Chạy Locust qua Docker Container (tùy chọn)
```powershell
docker run --rm -p 8089:8089 -v ${PWD}:/mnt/locust locustio/locust `
  -f /mnt/locust/smoke_test/smoke_test.py --host http://host.docker.internal:3000
```
*(Lưu ý: bên trong container phải gọi về máy chủ EShop qua `host.docker.internal:3000` thay vì `127.0.0.1:3000`).*

---

## 2. Bước 2 — Thu thập phiên mua sắm thực tế (Record & Playback với HAR)

Để kịch bản phản ánh đúng hành vi thật của ứng dụng web thay vì đoán mò API, ta thu thập lưu lượng mạng từ trình duyệt theo quy trình **Record & Playback**:

1. **Khởi chạy hệ thống EShop (Backend + Frontend):**
   ```powershell
   # Cửa sổ 1: Bật Backend API tại http://127.0.0.1:3000
   Set-Location "eshop-sut\backend"
   node server.js

   # Cửa sổ phụ: Bật giao diện Web EShop tại http://localhost:5173
   Set-Location "eshop-sut\frontend-web"
   npm run dev
   ```
2. **Bật trình ghi lưu lượng trên trình duyệt:**
   * Mở Chrome/Edge truy cập `http://localhost:5173`.
   * Nhấn **`F12`** mở **Developer Tools** → chọn tab **Network** → tích bật **Preserve log** và chọn bộ lọc **`Fetch/XHR`** (để chỉ giữ lại các lệnh gọi REST API `/api/...`, loại bỏ file ảnh/CSS tĩnh).
3. **Thực hiện 1 hành trình mua hàng hoàn chỉnh:**
   * Đăng nhập bằng tài khoản mẫu (`test@eshop.com` / mật khẩu `Test1234!`).
   * Gõ từ khóa tìm kiếm sản phẩm → bấm xem trang chi tiết sản phẩm → nhấn **Add to Cart**.
   * Mở giỏ hàng → nhập mã giảm giá (`SAVE10`) → nhấn **Apply** → nhấn **Checkout** để đặt hàng.
   * Mở trang lịch sử đơn hàng kiểm tra đơn vừa tạo.
4. **Xuất bản ghi `.har`:**
   * Nhấn biểu tượng **Export HAR...** trên thanh công cụ tab Network và lưu thành file `eshop_session.har`.
   * *Ghi chú công cụ:* Hệ sinh thái Locust có gói `har2locust` giúp chuyển thẳng file `.har` sang khung Python tuyến tính cho 1 người dùng, hoặc có thể kết hợp AI để gom nhóm hàm và chia tỷ lệ tải phễu như Bước 3.

---

## 3. Bước 3 — Chuyển HAR sang Script thô, Audit bắt lỗi & Chạy chứng minh

### 3.1. Sinh kịch bản thô ban đầu từ file HAR (`locust_har_raw.py`)
Đính kèm file `eshop_session.har` vào công cụ AI kèm Prompt yêu cầu sinh kịch bản Baseline:

> *"Mình đính kèm file `eshop_session.har` ghi lại phiên mua hàng trên EShop (Backend Node.js + SQLite chạy tại `http://127.0.0.1:3000`). Hãy viết kịch bản Python Locust cho bài Baseline Load Test: 50 Virtual Users chạy trong 5 phút, thời gian nghỉ think time 1–3 giây và phân bổ theo phễu: 70% tìm kiếm/xem danh sách, 25% xem chi tiết sản phẩm, 5% đặt hàng có áp mã giảm giá và xem lịch sử đơn. Ngưỡng SLO là P95 < 500ms và tỷ lệ lỗi < 1%."*

Kết quả thô ban đầu được lưu tại [`locust_har_raw.py`](locust_har_raw.py).

### 3.2. Review & Bắt 5 lỗi kỹ thuật khi đối chiếu với mã nguồn `server.js`
Không sử dụng mù quáng code sinh tự động, ta đối chiếu trực tiếp [`locust_har_raw.py`](locust_har_raw.py) với `eshop-sut/backend/server.js` & `database.js` và phát hiện **5 lỗi nghiêm trọng** (đã được ghi chú trực tiếp tại các nhãn `[LỖI 1..5]` trong file raw):

| Mã | Lỗi trong [`locust_har_raw.py`](locust_har_raw.py) | Hậu quả thực tế trên EShop | Cách khắc phục trong [`locust_har_fixed.py`](locust_har_fixed.py) |
| :-: | :--- | :--- | :--- |
| **1** | **Thiếu Data-Driven:** Gán cứng 1 tài khoản `test@eshop.com` từ HAR cho mọi VU. | Cả 50 VUs tranh chấp cùng `user_id = 2`; vi phạm giới hạn `max_uses_per_user = 1` của mã giảm giá. | `[SỬA 1]` Nạp `users.csv` vào `gevent.queue.Queue`, cấp độc quyền **1:1** trong `on_start()` và trả lại khi `on_stop()`. |
| **2** | **Sai cơ chế Locust:** Dùng `HttpUser` + `time.sleep(0.5)` và không có `catch_response=True`. | `time.sleep()` khóa cứng worker `gevent`; lọt lỗi **Silent 200** (`server.js:161` trả `200 {}`) và lỗi ID chẵn trả `price` kiểu `string` (`server.js:162`). | `[SỬA 2]` Chuyển sang **`FastHttpUser`**, dùng `gevent.sleep()`, ép kiểu giá qua `is_valid_price()` và bọc mọi API bằng `check_json(..., catch_response=True)`. |
| **3** | **Áp mã thiếu tham số:** Chỉ gửi `{"code": "SAVE10"}` thiếu `total_amount` & `user_id`. | `total_amount` bị `undefined` khiến `server.js:379` trả **`HTTP 400` trên 100% request**; ngoài ra `SAVE10` loại `percent` dính lỗi tính `1 - 10` ở `server.js:400`. | `[SỬA 3]` Đảm bảo tổng đơn `> 500,000`, gửi đủ `{code: "STRESS50K", total_amount, user_id}` và kiểm tra tiền giảm đúng `50,000 VND`. |
| **4** | **Nhảy cóc luồng nghiệp vụ:** Bỏ sót `POST /api/cart` và `POST /api/coupon-usage`. | Không tác động lên biến giỏ hàng `userCarts` trên RAM và không lưu lịch sử dùng mã vào bảng `coupon_usage`. | `[SỬA 4]` Khôi phục đủ 5 bước: `cart` → `apply-coupon` → `checkout` → `coupon-usage` → `my-orders`. |
| **5** | **Sai hợp đồng `camelCase` ở Checkout:** Gửi `{items, shippingAddress}`, thiếu `total_amount`. | `server.js:299` nhận `undefined`, ghi **`NULL` vào cột tiền/địa chỉ trong SQLite** nhưng vẫn trả **`HTTP 200 OK`** → báo **0% lỗi giả tạo** dù hỏng dữ liệu đơn hàng! | `[SỬA 5]` Gửi chuẩn `snake_case` `{total_amount, shipping_address}` và hậu kiểm đơn vừa tạo trong `GET /api/orders/my-orders`. |

### 3.3. Lệnh chạy chứng minh hậu quả bản lỗi vs bản đã sửa
```powershell
Set-Location "locust-eshop"

# 1. Chạy bản thô trên Web UI (mở http://localhost:8089 -> nhập 50 users, spawn rate 10)
#    Quan sát tab Failures: POST /api/apply-coupon báo đỏ 100% HTTP 400!
.\.venv\Scripts\python.exe -m locust -f locust_har_raw.py --host http://127.0.0.1:3000

# 2. Chạy đối chứng bản đã sửa (nạp D1 rồi chạy thử nhanh 30s -> 0.00% lỗi)
node seed_data.js --profile D1
$env:LOCUST_BASELINE_SECONDS='30'
.\.venv\Scripts\python.exe -m locust -f locust_har_fixed.py --headless --host http://127.0.0.1:3000
Remove-Item Env:LOCUST_BASELINE_SECONDS
```

---

## 4. Bước 4 — Kiến trúc kịch bản chuẩn hóa (`common.py`) & Nạp dữ liệu 4 mức `D0`–`D3`

Từ bản chuẩn [`locust_har_fixed.py`](locust_har_fixed.py), nhóm tách phần lõi dùng chung ra [`common.py`](common.py) và [`measurement.py`](measurement.py) để tái sử dụng thống nhất cho toàn bộ 6 kịch bản tải.

### 4.1. Năm cơ chế kỹ thuật cốt lõi trong `common.py` & `measurement.py`
1. **Data-Driven 1:1 & Hỗ trợ chia Shard nhiều Worker (`account_pool`):**
   * Đọc tài khoản từ `users.csv` vào `gevent.queue.Queue`. Mỗi VU đăng nhập đúng 1 lần lúc `on_start` (có giãn cách ngẫu nhiên `0–1.5s` tránh dồn cục), giữ JWT suốt phiên và trả lại tài khoản khi `on_stop`.
   * Khi chạy nhiều Worker, danh sách tài khoản tự chia lát cắt độc lập theo `LOCUST_WORKER_COUNT` và `LOCUST_WORKER_INDEX`.
2. **Think Time mô phỏng người dùng thật (`wait_time = between(1.0, 3.0)`):**
   * Mỗi VU nghỉ ngẫu nhiên `1–3 giây` giữa các tác vụ (và `0.3–0.7 giây` giữa các bước nhỏ trong giỏ hàng/thanh toán), đảm bảo không biến bài kiểm thử tải thành spam request phi thực tế.
3. **Workload Model dạng phễu bằng `@task`:**
   * `@task(70)` → `search()`: tìm kiếm & duyệt danh sách (`GET /api/products`) với từ khóa động 5 tầng (`30%` rỗng lấy cả danh sách, `25%` rộng, `25%` vừa, `17%` hẹp, `3%` không khớp).
   * `@task(25)` → `detail()`: xem chi tiết sản phẩm (`GET /api/products/:id`).
   * `@task(5)` → `checkout()`: chuỗi đặt hàng 5 bước; trong đó chia tiếp **40%** dùng mã hợp lệ `STRESS50K`, **10%** thử mã hết hạn `EXPIRED` (kỳ vọng `HTTP 400`), **50%** đặt không mã.
4. **Deep Checkpoints (`checked(..., catch_response=True)`):**
   * Kiểm tra cả mã HTTP lẫn cấu trúc JSON trả về, xử lý giá dạng chuỗi của ID chẵn, kiểm tra công thức giảm giá và xác nhận `orderId` mới đặt có mặt trong `my-orders`. Riêng nhánh âm `EXPIRED` nhận `HTTP 400` kèm `error` được đánh dấu `response.success()` để không làm nhiễu tỷ lệ lỗi hệ thống.
5. **Chấm SLO theo giai đoạn ổn định (`measurement.py`):**
   * Tự động phân tách request theo từng pha (`ramp_up`, `steady`, `ramp_down`, `drain`), chấm `PASS / FAIL` SLO trên pha ổn định `steady` và tự xuất `*_report.html` + `*_metrics.json` ngay khi bài test dừng.

### 4.2. Nạp dữ liệu kiểm thử với `seed_data.js` (4 Profile `D0` – `D3`)
Mặc định mỗi khi bật `node server.js`, Backend tự tạo lại bảng mới với chỉ **5 sản phẩm mẫu** — quá ít để bộc lộ điểm nghẽn quét bảng SQLite. Script [`seed_data.js`](seed_data.js) nạp dữ liệu quy mô lớn cùng mã `STRESS50K` (giảm `50,000 VND` cho đơn `> 500,000 VND`, tối đa `100` lượt/user) và tự xuất `users.csv` + `keywords.csv`:

| Profile | Lệnh chạy (từ `locust-eshop/`) | Tài khoản | Sản phẩm (Tổng) | Đơn hàng cũ | Dùng cho kịch bản |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **`D0`** | `node seed_data.js --profile D0` | 1,000 | 5 | 0 | Volume mốc đáy |
| **`D1`** | `node seed_data.js --profile D1` | 1,500 | 1,005 | 500 | **Smoke, Baseline, Stress-D1, Endurance** |
| **`D2`** | `node seed_data.js --profile D2` | 1,500 | 3,005 | 2,000 | **Spike, Stress-D2**, Volume mức trung |
| **`D3`** | `node seed_data.js --profile D3` | 2,000 | 5,005 | 5,000 | Volume mức cao nhất |

> **Quy tắc vàng khi seed dữ liệu:**
> 1. **Luôn bật `node server.js` trước rồi mới chạy `node seed_data.js`**, và **không khởi động lại `node server.js` sau khi đã seed** (vì khởi động lại server sẽ xóa trắng DB về 5 sản phẩm).
> 2. Khi muốn hạ từ profile lớn về profile nhỏ (ví dụ từ `D3` về `D1`), hãy tắt rồi bật lại `node server.js` trước để làm sạch DB rồi mới chạy `node seed_data.js --profile D1`.
> 3. Đầu mỗi lần chạy, hàm `run_preflight` trong `common.py` tự kiểm tra danh mục sản phẩm, đăng nhập mẫu và mã `STRESS50K`; nếu quên seed, Locust sẽ báo lỗi rõ ràng và dừng ngay.

---

## 5. Bước 5 đến Bước 8 — Thực thi trọn bộ 6 kịch bản kiểm thử & Giám sát CPU/RAM

### 5.1. Tổng quan 6 kịch bản kiểm thử

| Bước | Kịch bản | File script | Profile | Cấu hình VUs & Thời gian | Mục tiêu kiểm thử trọng tâm |
| :-: | :--- | :--- | :-: | :--- | :--- |
| **5** | **1. Smoke** | `smoke_test/smoke_test.py` | `D1` | 10 VU / ~20s | Kiểm tra thông suốt mọi API, cả ID lẻ/chẵn và nhánh âm coupon `400`. |
| **6** | **2. Baseline** | `baseline_load_test/baseline_load.py` | `D1` | 50 VU / 5 phút | Đo tải vận hành chuẩn (`70/25/5`, ramp 30s → giữ 4p → hạ 30s) để **chấm SLO**. |
| **7a** | **3. Volume** | `volume_test/volume_test.py` | `D0 → D3` | 100 VU / 5p × 4 | Giữ cố định VU, nâng DB từ 5 lên 5,005 sp đo tác động của truy vấn `SELECT *`. |
| **7b** | **4. Spike** | `spike_test/spike_test.py` | `D2` | 50 → 500 → 50 VU / 5p | Sốc tải gấp 10× trong 30s, giữ đỉnh 2p rồi hạ về 50 VU đo tốc độ tự hồi phục. |
| **8a** | **5. Stress** | `stress_test/stress_test.py` | `D1` & `D2` | 50 → 1,200 VU | Tăng bậc thang (`50→150→300→500→800→1,200`) dò **SLO Breach**, **Breaking Point** & `AUTO_STOP`. |
| **8b** | **6. Endurance** | `endurance_test/endurance_test.py` | `D1` | 100 VU / 30 phút | Ngâm tải dài hạn có ghi đơn thật (`60/20/10/10`) kiểm tra độ bền & rò rỉ RAM. |

### 5.2. Quy trình 3 cửa sổ Terminal chuẩn khi thực thi

#### Terminal 1 — Khởi động Backend EShop (mở suốt buổi test)
```powershell
Set-Location "eshop-sut\backend"
node server.js
```

#### Terminal 2 — Bật giám sát phần cứng `monitor_sut.ps1` (CPU, RAM & `TIME_WAIT`)
```powershell
Set-Location "locust-eshop"
.\monitor_sut.ps1 -OutCsv baseline_load_test\results\baseline_D1_50vu_5m_mon.csv -Port 3000
```
* Màn hình sẽ in dòng thông số theo từng giây (`Node CPU`, `Node RAM`, `Locust CPU`, `TIME_WAIT`).
* Khi bài test ở Terminal 3 chạy xong, nhấn **`Ctrl + C`** tại Terminal 2 để dừng ghi và xem bảng tổng kết `Avg / Peak CPU`, `Start / Peak / End / Delta RAM` ngay trên màn hình.

#### Terminal 3 — Nạp dữ liệu & Chạy Locust (chọn Web UI hoặc Headless)

##### Cách A: Chạy trực quan trên Locust Web UI (`http://localhost:8089`)
```powershell
Set-Location "locust-eshop"
node seed_data.js --profile D1
.\.venv\Scripts\python.exe -m locust -f baseline_load_test/baseline_load.py --host http://127.0.0.1:3000
```
* Mở trình duyệt vào **`http://localhost:8089`** → bấm **Start** *(không cần nhập số User hay Spawn rate vì `LoadTestShape` trong cả 6 bài đã tự điều khiển đường cong tải)*.
* Quan sát trực tiếp 3 tab: **Statistics** (RPS, `P50`, `P95`, `P99` từng API), **Charts** (3 biểu đồ thời gian thực) và **Failures**. Khi hết giờ hoặc bấm **Stop**, báo cáo HTML và JSON tự lưu vào `<kịch_bản>/results/`.

##### Cách B: Chạy tự động bằng dòng lệnh Headless cho cả 6 kịch bản
```powershell
Set-Location "locust-eshop"

# Bước 5 — Kịch bản 1: Smoke Test (D1 - 10 VU / ~20s)
node seed_data.js --profile D1
.\.venv\Scripts\python.exe -m locust -f smoke_test/smoke_test.py --headless --host http://127.0.0.1:3000 `
  --csv smoke_test/results/smoke_D1_10vu --csv-full-history

# Bước 6 — Kịch bản 2: Baseline Load Test (D1 - 50 VU / 5 phút)
node seed_data.js --profile D1
.\.venv\Scripts\python.exe -m locust -f baseline_load_test/baseline_load.py --headless --host http://127.0.0.1:3000 `
  --csv baseline_load_test/results/baseline_D1_50vu_5m --csv-full-history

# Bước 7a — Kịch bản 3: Volume Sweep (chạy lần lượt D0 -> D1 -> D2 -> D3, đổi hậu tố tương ứng)
node seed_data.js --profile D0
.\.venv\Scripts\python.exe -m locust -f volume_test/volume_test.py --headless --host http://127.0.0.1:3000 `
  --html volume_test/results/volume_D0_report.html --csv volume_test/results/volume_D0 --csv-full-history

# Bước 7b — Kịch bản 4: Spike Test (D2 - 50 -> 500 -> 50 VU / 5 phút)
node seed_data.js --profile D2
.\.venv\Scripts\python.exe -m locust -f spike_test/spike_test.py --headless --host http://127.0.0.1:3000 `
  --csv spike_test/results/spike_D2_50to500vu_5m --csv-full-history

# Bước 8a — Kịch bản 5: Stress Test tìm điểm gãy & AUTO_STOP (trên D1 và D2)
node seed_data.js --profile D1
.\.venv\Scripts\python.exe -m locust -f stress_test/stress_test.py --headless --host http://127.0.0.1:3000 `
  --html stress_test/results/stress_D1_report.html --csv stress_test/results/stress_D1 --csv-full-history

node seed_data.js --profile D2
.\.venv\Scripts\python.exe -m locust -f stress_test/stress_test.py --headless --host http://127.0.0.1:3000 `
  --html stress_test/results/stress_D2_report.html --csv stress_test/results/stress_D2 --csv-full-history

# Bước 8b — Kịch bản 6: Endurance / Soak Test (D1 - 100 VU / 30 phút)
node seed_data.js --profile D1
.\.venv\Scripts\python.exe -m locust -f endurance_test/endurance_test.py --headless --host http://127.0.0.1:3000 `
  --csv endurance_test/results/endurance_D1_100vu_30m --csv-full-history
```

*(Mẹo rút gọn thời gian khi muốn chạy thử nhanh trên lớp: đặt biến môi trường trước lệnh chạy, ví dụ `$env:LOCUST_BASELINE_SECONDS='30'`, `$env:LOCUST_VOLUME_SECONDS='60'`, `$env:LOCUST_STRESS_STAGE_SEC='15'`, hoặc `$env:LOCUST_ENDURANCE_SECONDS='120'`; chạy xong xóa bằng `Remove-Item Env:LOCUST_*`).*

#### Xuất biểu đồ tổng hợp PNG sau khi có CSV kết quả
```powershell
python generate_charts.py
```
Script tự xuất ảnh `*_chart.png` vào đúng thư mục `results/` của từng kịch bản đã có dữ liệu (`baseline_chart.png`, `volume_chart.png`, `spike_chart.png`, `stress_D1_chart.png`, `stress_D2_chart.png`, `endurance_chart.png`).

---

## 6. Cách đọc kết quả & Đối chiếu tiêu chuẩn nghiệm thu SLO

### 6.1. Bộ file đầu ra trong `<kịch_bản>/results/`
* **`*_report.html` / `*.html`**: Báo cáo giao diện web của Locust gồm bảng phân vị `50%..99%`, RPS, lỗi và biểu đồ theo thời gian.
* **`*_metrics.json`**: Kết quả tự chấm SLO trên pha ổn định `steady` cùng biên bản các sự kiện `slo_breach`, `breaking_point`, `auto_stop` (với bài Stress).
* **`*_stats.csv` & `*_stats_history.csv`**: Số liệu tổng hợp theo từng API và chuỗi thời gian từng giây.
* **`*_mon.csv`**: Nhật ký CPU (`%` của 1 nhân), RAM (`MB`) của Node.js/Locust và số cổng `TIME_WAIT`.
* **`*_chart.png`**: Biểu đồ kết hợp cả Client-side (VUs, RPS, P50/P95/P99) lẫn Server-side (CPU, RAM).

### 6.2. Bảng 5 tiêu chí nghiệm thu SLO

| Chỉ số | Ngưỡng cam kết SLO | Phạm vi áp dụng | Kết quả thực nghiệm Baseline (50 VU / 5p / D1) |
| :--- | :---: | :--- | :--- |
| **Độ trễ `P95`** | `<= 500 ms` | Smoke, Baseline, Volume, Endurance (`steady`) | **`32 ms`** (Đạt – `PASS`) |
| **Tỷ lệ lỗi HTTP** | `<= 1%` | Mọi kịch bản (trừ `400` kỳ vọng của `EXPIRED`) | **`0.00%`** trên `7,576` requests (Đạt – `PASS`) |
| **Thông lượng (RPS)** | `20 – 40 req/s` | Mức tải chuẩn 50 VUs | **`25.2 req/s`** (Đạt – `PASS`) |
| **CPU Backend (`node`)** | `< 80%` (1 nhân) | Baseline & Endurance | Trung bình **`3.5%`** (Đạt – `PASS`) |
| **RAM Backend (`node`)** | `< 300 MB` | Baseline & Endurance | Đỉnh **`156.5 MB`** (Đạt – `PASS`) |
| **Phục hồi sau Spike** | `P95 < 500 ms` trong ≤ 60s | Pha Recovery của Spike Test (500 → 50 VU) | Từ đỉnh `~9,993 ms` hạ về **`397 ms`** (`0% lỗi`, Đạt) |

> **Lưu ý đọc trạng thái trong `*_metrics.json`:** Các bài **Smoke, Baseline, Volume, Endurance** được chấm `PASS / FAIL` trực tiếp theo SLO. Hai bài **Spike** và **Stress** mang trạng thái `OBSERVATION` vì mục tiêu của chúng là cố tình đẩy hệ thống vượt ngưỡng (làm bão hòa 1 nhân CPU Node.js `> 100%` do `SELECT *` không phân trang và khóa ghi SQLite) nhằm tìm điểm gãy và kiểm chứng khả năng tự hồi phục.

---

## 7. Bước 9 — Chế độ chạy phân tán Master – Worker (Distributed Mode)

Do Python CPython có cơ chế khóa thông dịch toàn cục **GIL (Global Interpreter Lock)**, một tiến trình Locust đơn lẻ chỉ khai thác tối đa **1 nhân CPU**. Khi cần phát tải hàng nghìn VUs vượt quá sức mạnh 1 nhân, Locust hỗ trợ kiến trúc phân tán **1 Master + N Workers**:
* **Master (`--master`):** Mở giao diện Web UI tại cổng `8089`, điều phối kịch bản `LoadTestShape` và gom số liệu thống kê từ các Worker (bản thân Master không trực tiếp bắn HTTP request).
* **Workers (`--worker`):** Mỗi Worker là một tiến trình Python độc lập chạy trên một nhân CPU (hoặc máy vật lý khác) trực tiếp gửi tải vào EShop.
* **Chia Shard tài khoản không đụng độ:** Hàm `account_pool()` trong [`common.py`](common.py) đọc `LOCUST_WORKER_COUNT` và `LOCUST_WORKER_INDEX` để chia đều `users.csv` thành các phần rời nhau — đảm bảo Worker 0 và Worker 1 không bao giờ đăng nhập trùng tài khoản của nhau.

### Lệnh chạy thực tế 1 Master + 2 Workers trên máy Local (mở 3 cửa sổ/pane PowerShell tại `locust-eshop/`)

```powershell
# Cửa sổ A — Khởi chạy nút Master (quản lý Web UI tại http://localhost:8089)
node seed_data.js --profile D1
.\.venv\Scripts\python.exe -m locust -f baseline_load_test/baseline_load.py --master --host http://127.0.0.1:3000

# Cửa sổ B — Khởi chạy Worker 0 (nhận nửa danh sách tài khoản chẵn)
$env:LOCUST_WORKER_COUNT='2'; $env:LOCUST_WORKER_INDEX='0'
.\.venv\Scripts\python.exe -m locust -f baseline_load_test/baseline_load.py --worker --master-host 127.0.0.1

# Cửa sổ C — Khởi chạy Worker 1 (nhận nửa danh sách tài khoản lẻ)
$env:LOCUST_WORKER_COUNT='2'; $env:LOCUST_WORKER_INDEX='1'
.\.venv\Scripts\python.exe -m locust -f baseline_load_test/baseline_load.py --worker --master-host 127.0.0.1
```
Mở trình duyệt tại **`http://localhost:8089`**, góc trên bên phải sẽ hiển thị **`Workers: 2`** — bấm **Start** để cả 2 nhân CPU cùng hợp lực phát tải.

---

## 8. Bước 10 — Bốn hạn chế cốt lõi, Tái hiện trực tiếp 3 Failure Modes & Xử lý lỗi

### 8.1. Bốn hạn chế cốt lõi của công cụ Locust
1. **Hiệu năng đơn tiến trình thấp hơn k6 (Python + GIL):** Một tiến trình `HttpUser` (`requests`) tiêu tốn CPU nhiều hơn công cụ biên dịch bằng Go như k6. *Khắc phục:* dùng **`FastHttpUser`** (nhanh hơn 3–5 lần) và mở rộng nhiều tiến trình **`--master` / `--worker`**.
2. **Chỉ kiểm thử ở tầng giao thức mạng:** Locust chỉ trao đổi gói tin HTTP/JSON, không khởi chạy trình duyệt để thực thi JS hay dựng cây DOM/CSS nên không đo được các chỉ số trải nghiệm giao diện (FCP, LCP, CLS).
3. **Ít giao thức doanh nghiệp tích hợp sẵn hơn JMeter:** Mặc định chỉ hỗ trợ HTTP/HTTPS; khi cần kiểm thử JDBC, JMS, FTP, MQTT hay gRPC phải cài thêm thư viện mở rộng hoặc tự viết custom client bằng Python.
4. **Không tự thu thập tài nguyên nội tại của Server & mặc định là Closed Model:** Locust là bộ phát tải hộp đen từ bên ngoài nên bắt buộc phải kết hợp script giám sát như `monitor_sut.ps1` và đọc kết quả cẩn trọng trước hiện tượng Coordinated Omission.

---

### 8.2. Ba Failure Modes điển hình & Lệnh chạy tái hiện trực tiếp

#### Failure Mode 1 — Coordinated Omission trong mô hình đóng (Closed Model)
* **Kích hoạt (Trigger):** Backend bị treo chậm hoặc nghẽn khóa ghi SQLite (mất 3–10 giây mới phản hồi 1 request).
* **Triệu chứng (Symptom):** Vì mỗi VU của Locust hoạt động theo vòng lặp đóng (gửi request → đứng chờ nhận xong response → nghỉ `wait_time` → mới gửi request kế tiếp), toàn bộ các VU bị kẹt cứng trong trạng thái chờ và ngừng bắn tải mới lên server.
* **Cách phát hiện (Detection):** Báo cáo cuối bài vẫn hiện **`Failures = 0.00%`**, nhưng tổng số request hoàn thành và cột **RPS** tụt giảm đột ngột so với mức kỳ vọng.
* **Khắc phục (Mitigation):** Luôn kiểm tra đồng thời cả **Throughput (RPS)** lẫn **P95/P99** (tuyệt đối không kết luận hệ thống khỏe chỉ dựa vào `0% Error`); sử dụng `constant_throughput` / `constant_pacing` kèm số lượng VU đủ lớn khi cần ép tốc độ đầu vào cố định.
* **Lệnh chạy tái hiện trực tiếp (15 giây):**
  ```powershell
  .\.venv\Scripts\python.exe -m locust -f failure_demo_script/fm1_coordinated_omission.py `
    --headless -u 20 -r 20 -t 15s --host http://127.0.0.1:3000
  ```
  *(Quan sát bảng tổng kết — kết quả kiểm chứng thực tế: nhóm `Normal API` gửi được ~690 request, nhóm `Stalled API` chỉ gửi được ~40 request với độ trễ đúng 3000 ms, nhưng cả hai dòng đều `0.00% Fail`. Lưu ý: EShop chạy local quá nhanh nên không tự treo được, script dùng `gevent.sleep(3.0)` + ghi tay `response_time=3000` để mô phỏng một endpoint bị treo).*

#### Failure Mode 2 — Silent HTTP 200 (Pass ảo khi lỗi nghiệp vụ nằm trong JSON body)
* **Kích hoạt (Trigger):** Backend gặp lỗi dữ liệu/nghiệp vụ nhưng vẫn trả mã trạng thái `HTTP 200 OK` (ví dụ thực tế ngay tại `eshop-sut/backend/server.js` dòng 161: truy vấn `GET /api/products/999999` không tồn tại nhưng server trả `200 OK` kèm object rỗng `{}`; hoặc `POST /api/checkout` sai tên trường `camelCase` lưu `NULL` vào DB nhưng vẫn trả `200 OK`).
* **Triệu chứng (Symptom):** Nếu script chỉ gọi `self.client.get(...)` mặc định, Locust chỉ coi HTTP `>= 400` là lỗi nên chấm **Pass 100% (0% Fail)**.
* **Cách phát hiện (Detection):** Số lượng đơn hàng hợp lệ trong DB không khớp, hoặc phản hồi trả về thiếu các khóa JSON bắt buộc (`id`, `price`, `orderId`).
* **Khắc phục (Mitigation):** Bật `catch_response=True` và kiểm tra sâu các trường dữ liệu nghiệp vụ bằng `response.failure(...)` (như hàm `checked()` trong `common.py`).
* **Lệnh chạy tái hiện trực tiếp (10 giây — đối chứng song song trên cùng bảng kết quả):**
  ```powershell
  .\.venv\Scripts\python.exe -m locust -f failure_demo_script/fm2_silent_200.py `
    --headless -u 10 -r 10 -t 10s --host http://127.0.0.1:3000
  ```
  *(Quan sát bảng tổng kết: cùng gọi `/api/products/999999`, dòng `A. Naive` báo **`0.00% Fail`**, còn dòng `B. Checked` bắt trúng **`100.00% Fail: Silent HTTP 200`**!).*

#### Failure Mode 3 — Nghẽn cổ chai ngay tại máy phát tải (Client-side Bottleneck: `TIME_WAIT` & Python GIL)
* **Kích hoạt (Trigger):** Chạy tải lớn trên cùng máy cá nhân khi tắt tái sử dụng kết nối TCP Keep-Alive (`Connection: close`) hoặc chạy một tiến trình `HttpUser` đơn lẻ vượt quá năng lực 1 nhân CPU Python.
* **Triệu chứng (Symptom):** Hàng nghìn cổng động của Windows bị kẹt ở trạng thái `TIME_WAIT` (mặc định Windows giữ ~120 giây, dải cổng động mặc định chỉ ~16,384 cổng — kiểm chứng thực tế: chạy 80 VUs trong 10 giây làm `TIME_WAIT` tăng từ ~20 lên hơn 5,000) hoặc Locust in cảnh báo đỏ `CPU usage above 90%`; độ trễ `P95/P99` đo được vọt cao dù CPU và RAM của Backend EShop vẫn rất thấp.
* **Cách phát hiện (Detection):** Theo dõi cột `locust_cpu_core_pct` và `time_wait_count` trong file `*_mon.csv` của `monitor_sut.ps1` (hoặc đếm trực tiếp bằng `Get-NetTCPConnection`).
* **Khắc phục (Mitigation):** Luôn bật HTTP Keep-Alive (mặc định của `FastHttpUser`), chuyển từ `HttpUser` sang `FastHttpUser`, và tách tải qua nhiều tiến trình `--master` / `--worker`.
* **Lệnh chạy tái hiện trực tiếp (10 giây):**
  ```powershell
  # Trước khi chạy: kiểm tra số cổng TIME_WAIT hiện tại ở cổng 3000
  (Get-NetTCPConnection -State TimeWait -ErrorAction SilentlyContinue | Where-Object { $_.RemotePort -eq 3000 -or $_.LocalPort -eq 3000 }).Count

  # Chạy bài test tắt Keep-Alive (Connection: close) trong 10 giây
  .\.venv\Scripts\python.exe -m locust -f failure_demo_script/fm3_port_exhaustion.py `
    --headless -u 80 -r 80 -t 10s --host http://127.0.0.1:3000

  # Sau khi chạy: đếm lại thấy hàng nghìn cổng TIME_WAIT tồn đọng trên máy phát tải!
  (Get-NetTCPConnection -State TimeWait -ErrorAction SilentlyContinue | Where-Object { $_.RemotePort -eq 3000 -or $_.LocalPort -eq 3000 }).Count
  ```

---

### 8.3. Xử lý nhanh các sự cố thường gặp (Troubleshooting)
* **Lỗi `Need 1200 distinct test accounts; found ...`:** Số tài khoản trong `users.csv` ít hơn số VU kịch bản yêu cầu → chạy lại `node seed_data.js --profile D1` (1,500 users) hoặc `D3` (2,000 users).
* **Preflight báo `FAILED: login ... returned 401`:** Backend `node server.js` vừa được khởi động lại nên DB bị reset trắng về mặc định → chạy lại `node seed_data.js --profile ...` (và giữ nguyên cửa sổ server không khởi động lại).
* **`monitor_sut.ps1` báo `No process listening on port 3000`:** Backend `node server.js` chưa được bật ở Terminal 1.
* **`python generate_charts.py` báo thiếu `matplotlib`:** Cài bổ sung bằng `.\.venv\Scripts\python.exe -m pip install matplotlib numpy`.
