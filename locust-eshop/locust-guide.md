# SỔ TAY HƯỚNG DẪN KIỂM THỬ HIỆU NĂNG ESHOP VỚI LOCUST

* **Môn học:** Software Testing (CS423 / CSC15003) – FIT@HCMUS
* **Chủ đề:** T05 – Performance Testing (Nhóm 07)
* **Công cụ:** Locust `2.47.0` (`FastHttpUser` + `LoadTestShape`)
* **Hệ thống kiểm thử (SUT):** EShop Backend (`Node.js` + `Express` + `SQLite` tại `http://127.0.0.1:3000`)

---

## 📑 Mục lục

- [0. Cấu trúc thư mục `locust-eshop/` và chức năng từng file](#0-cấu-trúc-thư-mục-locust-eshop-và-chức-năng-từng-file)
- [1. Cài đặt môi trường & kiểm tra Locust](#1-cài-đặt-môi-trường--kiểm-tra-locust)
- [2. Cách hoạt động của bộ kịch bản Locust](#2-cách-hoạt-động-của-bộ-kịch-bản-locust)
- [3. Nạp dữ liệu kiểm thử với `seed_data.js` (4 Profile `D0` – `D3`)](#3-nạp-dữ-liệu-kiểm-thử-với-seed_datajs-4-profile-d0--d3)
- [4. Chi tiết 6 kịch bản kiểm thử](#4-chi-tiết-6-kịch-bản-kiểm-thử)
- [5. Hướng dẫn thực thi từng bước (Web UI, Headless, Giám sát & Biểu đồ)](#5-hướng-dẫn-thực-thi-từng-bước-web-ui-headless-giám-sát--biểu-đồ)
- [6. Cách đọc kết quả & đối chiếu tiêu chuẩn SLO](#6-cách-đọc-kết-quả--đối-chiếu-tiêu-chuẩn-slo)
- [7. Hạn chế của Locust, 3 Failure Modes & Xử lý lỗi thường gặp](#7-hạn-chế-của-locust-3-failure-modes--xử-lý-lỗi-thường-gặp)

---

## 0. Cấu trúc thư mục `locust-eshop/` và chức năng từng file

```text
locust-eshop/
├── common.py                  # Lớp nền EShopUser (FastHttpUser), Preflight, chia tài khoản 1:1 & chọn từ khóa động
├── measurement.py             # Đo theo giai đoạn, tính P95/P99, chấm SLO và tự lưu HTML + JSON vào results/
├── seed_data.js               # Nạp users, sản phẩm, đơn hàng & mã giảm giá vào SQLite theo 4 mức D0 / D1 / D2 / D3
├── monitor_sut.ps1            # Giám sát CPU (% 1 nhân), RAM và cổng TIME_WAIT của đúng tiến trình Backend cổng 3000
├── generate_charts.py         # Vẽ biểu đồ PNG từ các file CSV kết quả vào đúng thư mục results/ của từng kịch bản
│
├── smoke_test/
│   ├── smoke_test.py          # Kịch bản 1: Smoke Test (10 VU / ~20s, profile D1)
│   └── results/               # Lưu báo cáo HTML, JSON, CSV và log CPU/RAM của Smoke Test
├── baseline_load_test/
│   ├── baseline_load.py       # Kịch bản 2: Baseline Load (50 VU / 5 phút, profile D1)
│   └── results/               # Lưu kết quả và baseline_chart.png
├── volume_test/
│   ├── volume_test.py         # Kịch bản 3: Volume Sweep (100 VU qua 4 mức DB D0 -> D3)
│   └── results/               # Lưu kết quả và volume_chart.png
├── spike_test/
│   ├── spike_test.py          # Kịch bản 4: Spike Test (50 -> 500 -> 50 VU / 5 phút, profile D2)
│   └── results/               # Lưu kết quả và spike_chart.png
├── stress_test/
│   ├── stress_test.py         # Kịch bản 5: Stress Test (50 -> 1,200 VU, profile D1 & D2, có AUTO_STOP)
│   └── results/               # Lưu kết quả và stress_chart.png
├── endurance_test/
│   ├── endurance_test.py      # Kịch bản 6: Endurance Test (100 VU / 30 phút, profile D1)
│   └── results/               # Lưu kết quả và endurance_chart.png
│
├── users.csv                  # Danh sách tài khoản test (tự sinh khi chạy seed_data.js)
├── keywords.csv               # Danh sách từ khóa dự phòng (tự sinh theo profile DB)
├── requirements.txt           # Các gói Python cần cài đặt
├── locust-guide.md            # Tài liệu hướng dẫn sử dụng (file này)
└── .venv/                     # Môi trường ảo Python cục bộ (không đẩy lên Git)
```

---

## 1. Cài đặt môi trường & kiểm tra Locust

### 1.1. Yêu cầu trước khi bắt đầu
* **Python 3.10+** (dùng để chạy Locust và script vẽ biểu đồ).
* **Node.js 18+** (dùng để chạy EShop Backend và script nạp dữ liệu `seed_data.js`).

### 1.2. Cài đặt trong môi trường ảo `.venv`
Mở PowerShell và di chuyển vào thư mục `locust-eshop/`:

```powershell
# Bước 1: Tạo môi trường ảo (bỏ qua nếu thư mục .venv đã tồn tại)
python -m venv .venv

# Bước 2: Cài đặt Locust và các thư viện cần thiết
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# Bước 3: Kiểm tra phiên bản Locust
.\.venv\Scripts\python.exe -m locust -V
```
Kết quả hiển thị `locust 2.47.0` là cài đặt thành công.

*(Nếu muốn chạy bằng Docker thay vì cài Python trực tiếp:)*
```powershell
docker run --rm -p 8089:8089 -v ${PWD}:/mnt/locust locustio/locust `
  -f /mnt/locust/smoke_test/smoke_test.py --host http://host.docker.internal:3000
```

---

## 2. Cách hoạt động của bộ kịch bản Locust

Toàn bộ logic nghiệp vụ dùng chung được đặt trong [common.py](common.py) và kế thừa bởi cả 6 kịch bản, đáp ứng đầy đủ 3 trụ cột kiểm thử hiệu năng:

### 2.1. Record & Playback (thu thập luồng từ trình duyệt)
Để xây dựng kịch bản sát với ứng dụng thật, luồng API được thu thập bằng cách mở EShop trên Chrome/Edge → **DevTools (F12)** → tab **Network** (tích *Preserve log*) → thực hiện trọn chuỗi thao tác mua hàng → xuất file `.har` → chuyển sang khung script Python (`har2locust`), sau đó chuẩn hóa lại các phần xử lý token động, tài khoản riêng và kiểm tra dữ liệu trả về.

### 2.2. Bốn cơ chế cốt lõi trong `common.py`
1. **Data-Driven & chia tài khoản 1:1 (`on_start` / `on_stop`):**
   * Đọc danh sách tài khoản từ `users.csv` vào hàng đợi `gevent.queue.Queue`.
   * Khi bắt đầu (`on_start`), mỗi VU lấy riêng 1 tài khoản, nghỉ ngẫu nhiên 1 khoảng ngắn để tránh dồn cục đăng nhập, gọi `POST /api/login` đúng 1 lần rồi giữ JWT Token cho cả phiên. Khi kết thúc (`on_stop`), VU trả tài khoản lại vào hàng đợi.
2. **Think Time (`wait_time = between(1.0, 3.0)`):**
   * Mỗi VU nghỉ ngẫu nhiên `1–3 giây` giữa các thao tác để mô phỏng tốc độ đọc/bấm của người dùng thật thay vì gửi request liên tục không nghỉ.
3. **Phân bổ tải dạng phễu bằng `@task`:**
   * `@task(70)` → `search()`: tìm kiếm và duyệt danh sách sản phẩm (`GET /api/products`).
   * `@task(25)` → `detail()`: xem chi tiết sản phẩm (`GET /api/products/:id`).
   * `@task(5)` → `checkout()`: chuỗi đặt hàng 5 bước (`POST /api/cart` → `POST /api/apply-coupon` → `POST /api/checkout` → `POST /api/coupon-usage` → `GET /api/orders/my-orders`).
     * Trong nhánh đặt hàng chia tiếp: **40%** dùng mã hợp lệ `STRESS50K`, **10%** thử mã hết hạn `EXPIRED` (kỳ vọng HTTP `400`), **50%** đặt hàng không dùng mã.
4. **Checkpoint kiểm tra cả mã HTTP lẫn nội dung JSON (`catch_response=True`):**
   * Mọi request đều đi qua hàm `checked()` để kiểm tra: mã HTTP đúng, JSON hợp lệ, giá sản phẩm đúng kiểu (kể cả ID chẵn trả giá dạng chuỗi), số tiền giảm giá khớp công thức, và `orderId` mới đặt có xuất hiện trong danh sách `my-orders`.
   * Với nhánh `EXPIRED`, HTTP `400` kèm trường `error` được đánh dấu `response.success()` vì đây là phản hồi đúng nghiệp vụ.

---

## 3. Nạp dữ liệu kiểm thử với `seed_data.js` (4 Profile `D0` – `D3`)

Mỗi lần khởi động lại `node server.js`, Backend EShop sẽ tự tạo lại bảng trống với chỉ **5 sản phẩm mẫu**. Script `seed_data.js` giúp nạp nhanh dữ liệu vào SQLite (gồm tài khoản `user1@eshop.com..` mật khẩu `Test1234!`, sản phẩm, đơn hàng cũ và mã `STRESS50K`), đồng thời tự tạo file `users.csv` và `keywords.csv`.

### Bảng 4 mức dữ liệu (Profiles)

| Profile | Lệnh chạy | Tài khoản | Sản phẩm (Tổng) | Đơn hàng cũ | Dùng cho kịch bản |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **`D0`** | `node seed_data.js --profile D0` | 1,000 | 5 | 0 | Volume mốc đáy |
| **`D1`** | `node seed_data.js --profile D1` | 1,500 | 1,005 | 500 | **Smoke, Baseline, Stress-D1, Endurance** |
| **`D2`** | `node seed_data.js --profile D2` | 1,500 | 3,005 | 2,000 | **Spike, Stress-D2**, Volume mức trung |
| **`D3`** | `node seed_data.js --profile D3` | 2,000 | 5,005 | 5,000 | Volume mức cao nhất |

### Ghi chú quan trọng khi nạp dữ liệu
* **Luôn bật `node server.js` trước khi chạy `seed_data.js`**, và **không khởi động lại server sau khi đã seed** (nếu khởi động lại server, DB sẽ bị xóa trắng về 5 sản phẩm và cần chạy lại `seed_data.js`).
* Khi chuyển từ profile lớn sang profile nhỏ hơn (ví dụ từ `D2` về `D1`), hãy tắt rồi bật lại `node server.js` trước để làm sạch DB rồi mới chạy `node seed_data.js --profile D1`.
* **Mã giảm giá `STRESS50K`:** Giảm 50,000 VND cho đơn trên 500,000 VND, giới hạn `100` lượt/tài khoản (đủ dùng cho bài chạy dài 30 phút mà không bị hết lượt giữa chừng).
* **Từ khóa tìm kiếm động:** Khi chạy, VU tự lấy từ khóa ngẫu nhiên từ catalog thật theo 5 nhóm: `30%` rỗng (xem toàn bộ danh sách), `25%` từ khóa rộng, `25%` từ khóa vừa, `17%` sản phẩm cụ thể, `3%` không khớp (`nomatch_...`).
* **Kiểm tra đầu vào (`run_preflight`):** Ngay khi Locust bắt đầu, hệ thống tự kiểm tra server, danh sách sản phẩm, đăng nhập tài khoản mẫu và mã `STRESS50K`. Nếu quên seed hoặc server chưa mở, Locust sẽ dừng ngay và in thông báo lỗi rõ ràng.

---

## 4. Chi tiết 6 kịch bản kiểm thử

| Kịch bản | File | Profile | Cấu hình VUs & Thời gian | Mục tiêu kiểm thử |
| :--- | :--- | :---: | :--- | :--- |
| **1. Smoke** | `smoke_test/smoke_test.py` | `D1` | 10 VU / ~20s | Kiểm tra thông suốt mọi API, cả ID chẵn và nhánh coupon hết hạn 400. |
| **2. Baseline** | `baseline_load_test/baseline_load.py` | `D1` | 50 VU / 5 phút | Đo tải chuẩn (`70/25/5`, tăng 30s → giữ 4p → giảm 30s) để chấm **PASS/FAIL SLO**. |
| **3. Volume** | `volume_test/volume_test.py` | `D0 → D3` | 100 VU / 5p × 4 | Giữ nguyên VU, tăng dần DB từ 5 lên 5,005 sp để đo mức ảnh hưởng của dữ liệu. |
| **4. Spike** | `spike_test/spike_test.py` | `D2` | 50 → 500 → 50 VU / 5p | Tăng vọt 10× trong 30s, giữ đỉnh 2 phút rồi hạ về 50 VU đo khả năng hồi phục. |
| **5. Stress** | `stress_test/stress_test.py` | `D1` & `D2` | 50 → 1,200 VU | Tăng bậc (`50→150→300→500→800→1,200`, giữ 60s/bậc) tìm **SLO Breach**, **Breaking Point** và tự dừng (`AUTO_STOP`). |
| **6. Endurance** | `endurance_test/endurance_test.py` | `D1` | 100 VU / 30 phút | Ngâm tải có ghi (`60/20/10/10`) để kiểm tra chậm dần theo thời gian & rò rỉ RAM. |

**Cơ chế tự động tích hợp sẵn:**
* **Tự điều khiển tải (`LoadTestShape`):** Cả 6 kịch bản đều có class `LoadTestShape` tự tăng/giảm VU theo thời gian (không cần nhập tay số VU trên Web UI).
* **Tự lưu báo cáo (`measurement.py`):** Khi chạy xong (dù là Headless hay bấm Stop trên Web UI), hệ thống tự động lưu **`*_report.html`** và **`*_metrics.json`** vào thư mục `results/` của đúng kịch bản đó.

---

## 5. Hướng dẫn thực thi từng bước (Web UI, Headless, Giám sát & Biểu đồ)

### Bước 1 — Khởi động Backend EShop (Terminal 1)
```powershell
Set-Location "eshop-sut\backend"
node server.js
```
Chờ thấy dòng `Database initialized and seeded` trên màn hình (giữ cửa sổ này mở suốt quá trình kiểm thử).

### Bước 2 — Bật giám sát CPU & RAM Backend (Terminal 2)
Vì Locust chỉ đo ở phía client, mở thêm 1 cửa sổ PowerShell để ghi CPU/RAM của đúng tiến trình Node.js đang chạy ở cổng `3000`:
```powershell
Set-Location "locust-eshop"
.\monitor_sut.ps1 -OutCsv baseline_load_test\results\baseline_D1_50vu_5m_mon.csv -Port 3000
```
* Thay tên file `-OutCsv` tương ứng với bài bạn sắp chạy (ví dụ `spike_test\results\spike_D2_50to500vu_5m_mon.csv`).
* Khi bài test kết thúc, nhấn **`Ctrl + C`** ở cửa sổ này để dừng ghi và xem bảng tổng kết CPU/RAM.

### Bước 3 — Nạp dữ liệu & Chạy kịch bản (Terminal 3)

Bạn có thể chạy theo **2 chế độ**: **Web UI** (xem biểu đồ trực tiếp trên trình duyệt) hoặc **Headless** (chạy dòng lệnh tự động xuất đủ file).

#### Chế độ A: Chạy trên Web UI (`http://localhost:8089`)
1. Nạp dữ liệu đúng profile và khởi chạy Locust (không có cờ `--headless`):
   ```powershell
   Set-Location "locust-eshop"
   node seed_data.js --profile D1
   .\.venv\Scripts\python.exe -m locust -f baseline_load_test/baseline_load.py --host http://127.0.0.1:3000
   ```
2. Mở trình duyệt và truy cập **`http://localhost:8089`**.
3. Bấm nút **Start** *(không cần điền Number of users hay Spawn rate vì `LoadTestShape` tự điều khiển)*.
4. Theo dõi trực tiếp trên 3 tab chính:
   * **Statistics:** xem số request, RPS, `P50`, `P95`, `P99` và tỷ lệ lỗi của từng API.
   * **Charts:** xem 3 biểu đồ đường theo thời gian (*Total RPS*, *Response Times*, *Number of Users*).
   * **Failures:** kiểm tra ngay nếu có lỗi HTTP hoặc lỗi checkpoint.
5. Khi kịch bản chạy hết thời gian (hoặc bạn bấm **Stop**), file **`*_report.html`** và **`*_metrics.json`** sẽ tự lưu vào `<thư_mục_kịch_bản>/results/`. Bạn cũng có thể tải thêm CSV ở tab **Download Data**.

#### Chế độ B: Chạy dòng lệnh Headless (tự chạy đến hết và lưu file)

Ý nghĩa các tham số dùng trong lệnh:
* `-f <file>`: đường dẫn file kịch bản cần chạy.
* `--headless`: chạy không mở Web UI, tự dừng khi hết thời lượng.
* `--host http://127.0.0.1:3000`: địa chỉ Backend EShop.
* `--csv <tiền_tố> --csv-full-history`: xuất thêm file `*_stats.csv` và `*_stats_history.csv` từng giây (dùng để vẽ biểu đồ bằng `generate_charts.py`).
* `--html <file>`: *(tùy chọn)* chỉ định tên file HTML riêng nếu muốn lưu nhiều lần chạy khác nhau trong cùng thư mục `results/` mà không bị ghi đè.

Lệnh chạy cụ thể cho từng kịch bản (từ thư mục `locust-eshop/`):

```powershell
# 1. Smoke Test (D1 - ~20s)
node seed_data.js --profile D1
.\.venv\Scripts\python.exe -m locust -f smoke_test/smoke_test.py --headless --host http://127.0.0.1:3000 `
  --csv smoke_test/results/smoke_D1_10vu --csv-full-history

# 2. Baseline Load Test (D1 - 50 VU / 5 phút)
node seed_data.js --profile D1
.\.venv\Scripts\python.exe -m locust -f baseline_load_test/baseline_load.py --headless --host http://127.0.0.1:3000 `
  --csv baseline_load_test/results/baseline_D1_50vu_5m --csv-full-history

# 3. Volume Sweep Test (chạy lần lượt D0 -> D1 -> D2 -> D3; đổi tên --html và --csv cho từng mức)
node seed_data.js --profile D0
.\.venv\Scripts\python.exe -m locust -f volume_test/volume_test.py --headless --host http://127.0.0.1:3000 `
  --html volume_test/results/volume_D0_report.html --csv volume_test/results/volume_D0 --csv-full-history

# 4. Spike Test (D2 - 50 -> 500 -> 50 VU / 5 phút)
node seed_data.js --profile D2
.\.venv\Scripts\python.exe -m locust -f spike_test/spike_test.py --headless --host http://127.0.0.1:3000 `
  --csv spike_test/results/spike_D2_50to500vu_5m --csv-full-history

# 5. Stress Test (chạy trên D1 và D2; có tự dừng AUTO_STOP)
node seed_data.js --profile D1
.\.venv\Scripts\python.exe -m locust -f stress_test/stress_test.py --headless --host http://127.0.0.1:3000 `
  --html stress_test/results/stress_D1_report.html --csv stress_test/results/stress_D1 --csv-full-history

node seed_data.js --profile D2
.\.venv\Scripts\python.exe -m locust -f stress_test/stress_test.py --headless --host http://127.0.0.1:3000 `
  --html stress_test/results/stress_D2_report.html --csv stress_test/results/stress_D2 --csv-full-history

# 6. Endurance Test (D1 - 100 VU / 30 phút)
node seed_data.js --profile D1
.\.venv\Scripts\python.exe -m locust -f endurance_test/endurance_test.py --headless --host http://127.0.0.1:3000 `
  --csv endurance_test/results/endurance_D1_100vu_30m --csv-full-history
```

#### Tùy chỉnh nhanh thời gian hoặc số VU bằng biến môi trường
Nếu muốn chạy thử ngắn hơn trước khi chạy đủ thời lượng, đặt biến môi trường PowerShell ngay trước lệnh `locust`:
* **Baseline:** `$env:LOCUST_BASELINE_VUS='50'; $env:LOCUST_BASELINE_SECONDS='60'`
* **Volume:** `$env:LOCUST_VOLUME_VUS='100'; $env:LOCUST_VOLUME_SECONDS='60'`
* **Stress:** `$env:LOCUST_STRESS_STAGE_SEC='15'; $env:LOCUST_MAX_VUS='500'; $env:LOCUST_AUTO_STOP='1'`
* **Endurance:** `$env:LOCUST_ENDURANCE_VUS='100'; $env:LOCUST_ENDURANCE_SECONDS='300'`

*(Chạy xong muốn trả về mặc định thì xóa biến bằng `Remove-Item Env:LOCUST_*`).*

### Bước 4 — Vẽ biểu đồ PNG vào `results/` của từng kịch bản
Sau khi đã có file `*_stats.csv`, `*_stats_history.csv` và `*_mon.csv`, chạy:
```powershell
Set-Location "locust-eshop"
python generate_charts.py
```
Script sẽ tự động bỏ qua các bài chưa có dữ liệu và xuất ảnh PNG vào đúng thư mục `results/` của từng bài (ví dụ `baseline_load_test/results/baseline_chart.png`, `spike_test/results/spike_chart.png`).

---

## 6. Cách đọc kết quả & đối chiếu tiêu chuẩn SLO

### 6.1. Ý nghĩa các file trong `<kịch_bản>/results/`
* **`*_report.html`**: Báo cáo HTML trực quan mở bằng trình duyệt (gồm bảng thống kê từng API, bảng phân vị `50%..99%` và 3 biểu đồ đường).
* **`*_metrics.json`**: Kết quả chấm SLO tự động theo từng giai đoạn (`ramp_up`, `steady`, `ramp_down`, `drain`) và danh sách mốc sự kiện Stress (`slo_breach`, `breaking_point`, `auto_stop`).
* **`*_stats.csv` & `*_stats_history.csv`**: Dữ liệu dạng bảng tổng hợp và lịch sử từng giây.
* **`*_mon.csv`**: Log CPU (% 1 nhân), RAM (MB) và số kết nối `TIME_WAIT` của cả Backend và Locust.
* **`*_chart.png`**: Biểu đồ tổng hợp độ trễ + CPU/RAM sinh bởi `generate_charts.py`.

### 6.2. Bảng tiêu chuẩn đánh giá SLO

| Chỉ số | Ngưỡng đạt chuẩn | Áp dụng cho |
| :--- | :---: | :--- |
| **Độ trễ `P95`** | `<= 500 ms` | Smoke, Baseline, Volume, Endurance (giai đoạn ổn định `steady`) |
| **Tỷ lệ lỗi HTTP** | `<= 1%` | Tất cả kịch bản (không tính HTTP `400` kỳ vọng của mã `EXPIRED`) |
| **CPU Backend (`node`)** | `< 80%` (1 nhân) | Baseline & Endurance |
| **RAM Backend (`node`)** | `< 300 MB` | Baseline & Endurance |
| **Phục hồi sau Spike** | `P95 < 500 ms` trong ≤ 60s | Giai đoạn Recovery của Spike Test |

> **Cách phân biệt trạng thái:** **Smoke, Baseline, Volume, Endurance** được chấm trực tiếp `PASS / FAIL` theo SLO. Còn **Spike và Stress** có trạng thái `OBSERVATION` (quan sát), vì mục tiêu của 2 bài này là cố tình đẩy vượt ngưỡng để đo khả năng phục hồi và tìm điểm gãy.

---

## 7. Hạn chế của Locust, 3 Failure Modes & Xử lý lỗi thường gặp

### 7.1. Bốn hạn chế cốt lõi của Locust
1. **Hiệu năng đơn luồng kém hơn k6 (Python + GIL):** Một process Locust dùng `HttpUser` (`requests`) tiêu tốn nhiều CPU hơn k6 (Go). *Khắc phục:* dùng **`FastHttpUser`** (`geventhttpclient`, nhanh hơn 3–5 lần — đã áp dụng trong `common.py`) hoặc chạy phân tán **`--master` / `--worker`** trên nhiều nhân/máy.
2. **Chỉ kiểm thử ở tầng giao thức mạng:** Không chạy trình duyệt thật nên không đo được thời gian render DOM, CSS, JS (LCP, CLS).
3. **Ít giao thức doanh nghiệp có sẵn hơn JMeter:** Mặc định chỉ mạnh HTTP/HTTPS; các giao thức khác (gRPC, WebSocket, MQTT, JDBC) cần cài thêm plugin hoặc tự viết client bằng Python.
4. **Không tự đo CPU/RAM server & mặc định là Closed Model:** Locust là công cụ black-box nên cần chạy kèm `monitor_sut.ps1`, và cần hiểu cơ chế chờ phản hồi của Closed Model khi đọc RPS.

### 7.2. Ba Failure Modes điển hình trên Locust

1. **Failure Mode 1 — Coordinated Omission (Cạm bẫy Closed Model):**
   * *Nguyên nhân:* Khi Backend bị chậm hoặc nghẽn khóa ghi SQLite (phản hồi mất 5–10 giây), các VU của Locust phải đứng chờ response mới gửi tiếp request sau.
   * *Hậu quả:* Tỷ lệ lỗi vẫn báo **`0%`**, nhưng thực tế **tổng thông lượng RPS tụt mạnh**, che giấu tình trạng nghẽn của hệ thống.
   * *Khắc phục:* Luôn đọc song song cả **RPS** lẫn **Latency** (không chỉ nhìn Error Rate); cân nhắc dùng `constant_throughput` / `constant_pacing` (kèm đủ số VU) hoặc tăng worker.
2. **Failure Mode 2 — Silent HTTP 200 (Pass ảo khi lỗi nghiệp vụ):**
   * *Nguyên nhân:* API trả mã HTTP `200 OK` nhưng nội dung JSON bên trong lại báo lỗi nghiệp vụ (ví dụ thiếu `orderId` hoặc `{"success": false}`).
   * *Hậu quả:* Nếu không kiểm tra body bằng `catch_response=True`, Locust báo xanh 0% lỗi dù không tạo được đơn hàng nào.
   * *Khắc phục:* Bọc mọi request trong `with self.client.request(..., catch_response=True)` và kiểm tra sâu các trường JSON bắt buộc (đã cài sẵn trong hàm `checked()` của `common.py`).
3. **Failure Mode 3 — Nghẽn ở chính máy phát tải (Client-side Bottleneck):**
   * *Biểu hiện 1 (Cạn cổng `TIME_WAIT` trên Windows):* Nếu tắt Keep-Alive (`Connection: close`) hoặc dùng client không tái sử dụng socket ở tải 500+ VU, Windows sẽ tồn đọng hàng nghìn cổng `TIME_WAIT`, gây lỗi `BindException` và làm tăng `P95` giả tạo.
   * *Biểu hiện 2 (Nghẽn CPU Python / GIL):* Chạy `HttpUser` đơn tiến trình ở tải cao khiến Locust báo cảnh báo **`"CPU usage above 90%"`**, làm sai lệch thời gian đo.
   * *Khắc phục:* Dùng **`FastHttpUser`**, theo dõi thêm cột `locust_cpu_core_pct` và `time_wait_count` trong `*_mon.csv`, và chạy `--master` + `--worker` khi cần vượt năng lực 1 nhân Python.

### 7.3. Xử lý nhanh các lỗi hay gặp khi chạy local
* **Lỗi `Need 1200 distinct test accounts; found ...`:** Số tài khoản trong `users.csv` ít hơn số VU kịch bản cần → chạy lại `node seed_data.js --profile D1` (1,500 users) hoặc `D2` (1,500 users).
* **Preflight báo `FAILED: login ... returned 401`:** Server vừa khởi động lại nên DB bị reset về mặc định → chạy lại `node seed_data.js --profile ...` (không tắt server sau khi seed).
* **`monitor_sut.ps1` báo không tìm thấy tiến trình cổng 3000:** Backend `node server.js` chưa được bật ở Terminal 1.
* **`python generate_charts.py` báo thiếu `matplotlib`:** Cài thêm bằng `pip install matplotlib numpy` (hoặc chạy bằng Python hệ thống đã cài sẵn `matplotlib`).
