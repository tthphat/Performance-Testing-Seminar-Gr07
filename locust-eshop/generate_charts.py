"""
Script vẽ biểu đồ hiệu năng PNG (CPU, RAM, RPS, p50/p95/p99)
từ các file CSV kết quả của Locust và monitor_sut.ps1 trong từng thư mục kịch bản.
"""
import csv
import statistics
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
SEARCH_DIRS = [
    ROOT / "smoke_test" / "results",
    ROOT / "baseline_load_test" / "results",
    ROOT / "volume_test" / "results",
    ROOT / "spike_test" / "results",
    ROOT / "stress_test" / "results",
    ROOT / "endurance_test" / "results",
]


def save_chart(fig, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path)
    plt.close(fig)
    return path

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#cbd5e1",
    "axes.linewidth": 0.9,
    "axes.grid": True,
    "grid.color": "#e2e8f0",
    "grid.linestyle": "--",
    "grid.alpha": 0.8,
    "figure.facecolor": "white",
    "axes.facecolor": "#f8fafc",
})

C_BLUE = "#2563eb"
C_TEAL = "#0d9488"
C_AMBER = "#d97706"
C_RED = "#dc2626"
C_PURPLE = "#7c3aed"
C_SLATE = "#475569"


def find_result_file(filename):
    for d in SEARCH_DIRS:
        candidate = d / filename
        if candidate.exists():
            return candidate
    raise FileNotFoundError(f"Không tìm thấy {filename} trong các thư mục results/")


def read_history(run_name):
    rows = []
    with find_result_file(f"{run_name}_stats_history.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r.get("Name") == "Aggregated":
                rows.append(r)
    t0 = int(rows[0]["Timestamp"])
    def num(v):
        return float(v) if v not in ("", "N/A", None) else 0.0
    return {
        "t": [int(r["Timestamp"]) - t0 for r in rows],
        "vus": [num(r["User Count"]) for r in rows],
        "rps": [num(r["Requests/s"]) for r in rows],
        "p50": [num(r["50%"]) for r in rows],
        "p95": [num(r["95%"]) for r in rows],
        "p99": [num(r["99%"]) for r in rows],
    }


def read_monitor(run_name):
    rows = []
    with find_result_file(f"{run_name}_mon.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            rows.append({
                "t": float(r["elapsed_s"]),
                "cpu": float(r["node_cpu_core_pct"]),
                "ram_ws": float(r["node_ram_ws_mb"]),
                "ram_priv": float(r["node_ram_private_mb"]),
                "tw": int(r["time_wait_count"]),
            })
    return rows


def read_stats(run_name):
    with find_result_file(f"{run_name}_stats.csv").open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


# ============================================================================
# 1. Volume Sweep (D0 -> D1 -> D2 -> STRESS @ 50 VUs)
# ============================================================================
def chart_volume():
    profiles = [
        ("D0\n(5 sp)", "volume_D0_50vu"),
        ("D1\n(1.005 sp)", "volume_D1_50vu"),
        ("D2\n(3.005 sp)", "volume_D2_50vu"),
        ("STRESS\n(5.005 sp)", "volume_STRESS_50vu"),
    ]
    labels, p50s, p95s, p99s, cpus, rams = [], [], [], [], [], []
    for lbl, run in profiles:
        labels.append(lbl)
        agg = [r for r in read_stats(run) if r["Name"] == "Aggregated"][0]
        p50s.append(float(agg["50%"]))
        p95s.append(float(agg["95%"]))
        p99s.append(float(agg["99%"]))
        mon = read_monitor(run)
        cpus.append(statistics.mean(m["cpu"] for m in mon))
        rams.append(max(m["ram_ws"] for m in mon))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.2), dpi=180)
    x = np.arange(len(labels))
    w = 0.25

    b1 = ax1.bar(x - w, p50s, w, label="p50 (ms)", color=C_TEAL)
    b2 = ax1.bar(x, p95s, w, label="p95 (ms)", color=C_AMBER)
    b3 = ax1.bar(x + w, p99s, w, label="p99 (ms)", color=C_RED)
    ax1.axhline(500, color=C_RED, linestyle="--", linewidth=1.3, label="SLO p95 = 500 ms")
    for bars in (b1, b2, b3):
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 8, f"{h:.0f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels)
    ax1.set_ylabel("Độ trễ phản hồi (ms)")
    ax1.set_ylim(0, max(p99s) * 1.18)
    ax1.set_title("Độ trễ p50 / p95 / p99 theo kích thước Catalog (50 VU)")
    ax1.legend(loc="upper left", fontsize=8.5)

    ax2_r = ax2.twinx()
    l1 = ax2.plot(x, cpus, marker="o", linewidth=2.4, color=C_BLUE, label="Node CPU avg (% 1 nhân)")
    ax2.axhline(80, color=C_BLUE, linestyle=":", linewidth=1.2, label="SLO CPU = 80% (1 nhân)")
    l2 = ax2_r.plot(x, rams, marker="s", linewidth=2.4, color=C_PURPLE, label="Node RAM peak (MB)")
    ax2_r.axhline(300, color=C_PURPLE, linestyle="--", linewidth=1.2, label="SLO RAM = 300 MB")
    for i, (c, r) in enumerate(zip(cpus, rams)):
        ax2.annotate(f"{c:.1f}%", (x[i], c), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8.5, color=C_BLUE, fontweight="bold")
        ax2_r.annotate(f"{r:.0f} MB", (x[i], r), textcoords="offset points", xytext=(0, -14), ha="center", fontsize=8.5, color=C_PURPLE, fontweight="bold")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels)
    ax2.set_ylabel("Node CPU (% của 1 nhân)", color=C_BLUE)
    ax2_r.set_ylabel("Node RAM Working Set (MB)", color=C_PURPLE)
    ax2.set_ylim(0, 118)
    ax2_r.set_ylim(0, 340)
    ax2.set_title("CPU & RAM tiến trình Node.js theo kích thước Catalog")
    lines = l1 + l2 + [ax2.get_lines()[1], ax2_r.get_lines()[1]]
    ax2.legend(lines, [l.get_label() for l in lines], loc="upper left", fontsize=8.2)

    fig.suptitle("LT-02 Volume Sweep — Ảnh hưởng của khối lượng dữ liệu tại tải cố định 50 VU", fontsize=13, fontweight="bold")
    fig.tight_layout()
    return save_chart(fig, ROOT / "volume_test" / "results" / "volume_chart.png")


# ============================================================================
# 2. Baseline Load (50 VUs, 5m, D1): Per-Endpoint Latency + CPU/RAM Timeline
# ============================================================================
def chart_baseline():
    stats = [r for r in read_stats("baseline_D1_50vu_5m") if r["Name"] != "Aggregated"]
    stats.sort(key=lambda r: float(r["95%"]))
    names = [r["Name"] for r in stats]
    p50s = [float(r["50%"]) for r in stats]
    p95s = [float(r["95%"]) for r in stats]
    p99s = [float(r["99%"]) for r in stats]

    mon = read_monitor("baseline_D1_50vu_5m")
    t = [m["t"] for m in mon]
    cpu = [m["cpu"] for m in mon]
    ram = [m["ram_ws"] for m in mon]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2), dpi=180)
    y = np.arange(len(names))
    h = 0.26
    ax1.barh(y - h, p50s, h, label="p50 (ms)", color=C_TEAL)
    ax1.barh(y, p95s, h, label="p95 (ms)", color=C_AMBER)
    ax1.barh(y + h, p99s, h, label="p99 (ms)", color=C_RED)
    for i, v in enumerate(p95s):
        ax1.text(v + 0.8, y[i], f"{v:.0f} ms", va="center", fontsize=8, fontweight="bold", color="#92400e")
    ax1.set_yticks(y)
    ax1.set_yticklabels(names, fontsize=8.5)
    ax1.set_xlabel("Độ trễ phản hồi (ms) — SLO p95 < 500 ms")
    ax1.set_xlim(0, max(p99s) * 1.25)
    ax1.set_title("Độ trễ p50 / p95 / p99 theo từng Endpoint (Baseline 50 VU)")
    ax1.legend(loc="lower right", fontsize=8.5)

    ax2_r = ax2.twinx()
    l1 = ax2.plot(t, cpu, color=C_BLUE, linewidth=1.6, alpha=0.9, label="Node CPU (% 1 nhân)")
    ax2.axhline(80, color=C_BLUE, linestyle=":", linewidth=1.2, label="SLO CPU = 80%")
    l2 = ax2_r.plot(t, ram, color=C_PURPLE, linewidth=2.0, label="Node RAM (MB)")
    ax2_r.axhline(300, color=C_PURPLE, linestyle="--", linewidth=1.2, label="SLO RAM = 300 MB")
    ax2.set_xlabel("Thời gian chạy (giây)")
    ax2.set_ylabel("Node CPU (% của 1 nhân)", color=C_BLUE)
    ax2_r.set_ylabel("Node RAM Working Set (MB)", color=C_PURPLE)
    ax2.set_ylim(0, 100)
    ax2_r.set_ylim(0, 330)
    ax2.set_title("Tài nguyên Node.js trong 5 phút Baseline (D1)")
    lines = l1 + l2 + [ax2.get_lines()[1], ax2_r.get_lines()[1]]
    ax2.legend(lines, [l.get_label() for l in lines], loc="center right", fontsize=8.2)

    fig.suptitle("LT-01 Baseline Load (50 VU, 5 phút, Profile D1 — 7.292 reqs, 0% lỗi)", fontsize=13, fontweight="bold")
    fig.tight_layout()
    return save_chart(fig, ROOT / "baseline_load_test" / "results" / "baseline_chart.png")


# ============================================================================
# 3. Spike Test (50 -> 500 VUs, 5m, D2): VUs/RPS, Latency, CPU/RAM by Phase
# ============================================================================
def chart_spike():
    h = read_history("spike_D2_50to500vu_5m")
    mon = read_monitor("spike_D2_50to500vu_5m")
    tm = [m["t"] for m in mon]
    cpu = [m["cpu"] for m in mon]
    ram = [m["ram_ws"] for m in mon]

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12.5, 9.2), sharex=True, dpi=180)
    phases = [
        (0, 60, "#e0f2fe", "Pre (50 VU)"),
        (60, 90, "#fef3c7", "Ramp"),
        (90, 210, "#fee2e2", "Peak (500 VU)"),
        (210, 240, "#fef3c7", "Down"),
        (240, 300, "#dcfce7", "Recovery (50 VU)"),
    ]
    for ax in (ax1, ax2, ax3):
        for lo, hi, col, _ in phases:
            ax.axvspan(lo, hi, color=col, alpha=0.35, zorder=0)

    # Row 1: VUs & RPS
    ax1_r = ax1.twinx()
    l1 = ax1.plot(h["t"], h["vus"], color=C_SLATE, linewidth=2.2, label="Active VUs")
    l2 = ax1_r.plot(h["t"], h["rps"], color=C_TEAL, linewidth=1.8, label="RPS (req/s)")
    ax1.set_ylabel("Active VUs", color=C_SLATE)
    ax1_r.set_ylabel("Throughput (req/s)", color=C_TEAL)
    ax1.set_title("Lưu lượng người dùng (VUs) & Thông lượng (RPS) qua 5 pha")
    for lo, hi, _, lbl in phases:
        ax1.text((lo + hi) / 2, 530, lbl, ha="center", va="top", fontsize=8.5, fontweight="bold", color="#334155")
    ax1.set_ylim(0, 580)
    ax1.legend(l1 + l2, [l.get_label() for l in l1 + l2], loc="upper left", fontsize=8.5)

    # Row 2: p50 / p95 / p99
    ax2.plot(h["t"], h["p50"], color=C_TEAL, linewidth=1.6, label="p50 (ms)")
    ax2.plot(h["t"], h["p95"], color=C_AMBER, linewidth=2.2, label="p95 (ms)")
    ax2.plot(h["t"], h["p99"], color=C_RED, linewidth=1.6, alpha=0.85, label="p99 (ms)")
    ax2.axhline(500, color=C_RED, linestyle="--", linewidth=1.3, label="SLO p95 = 500 ms")
    ax2.set_ylabel("Độ trễ (ms)")
    ax2.set_title("Độ trễ p50 / p95 / p99 — Đỉnh 1.900 ms và phục hồi về 32 ms ở Recovery")
    ax2.legend(loc="upper left", fontsize=8.5, ncol=2)

    # Row 3: CPU & RAM
    ax3_r = ax3.twinx()
    lc = ax3.plot(tm, cpu, color=C_BLUE, linewidth=1.8, label="Node CPU (% 1 nhân)")
    ax3.axhline(100, color=C_BLUE, linestyle=":", linewidth=1.2, label="Bão hòa 1 nhân (100%)")
    lr = ax3_r.plot(tm, ram, color=C_PURPLE, linewidth=2.0, label="Node RAM (MB)")
    ax3_r.axhline(300, color=C_PURPLE, linestyle="--", linewidth=1.2, label="SLO RAM = 300 MB")
    ax3.set_xlabel("Thời gian chạy (giây)")
    ax3.set_ylabel("Node CPU (% 1 nhân)", color=C_BLUE)
    ax3_r.set_ylabel("Node RAM (MB)", color=C_PURPLE)
    ax3.set_ylim(0, 125)
    ax3_r.set_ylim(0, 560)
    ax3.set_title("CPU (chạm 103.3% ở Peak → hồi 19.6%) & RAM (500.6 MB → thu hồi 238.4 MB)")
    lines = lc + lr + [ax3.get_lines()[1], ax3_r.get_lines()[1]]
    ax3.legend(lines, [l.get_label() for l in lines], loc="upper left", fontsize=8.2, ncol=2)

    fig.suptitle("LT-04 Spike Test (50 → 500 VU trong 30s, Profile D2 — 30.335 reqs, 0% lỗi)", fontsize=13, fontweight="bold")
    fig.tight_layout()
    return save_chart(fig, ROOT / "spike_test" / "results" / "spike_chart.png")


# ============================================================================
# 4. Stress Test & Breaking Point (STRESS 5,005 sp, 50 -> 1,200 VUs)
# ============================================================================
def chart_stress():
    h = read_history("stress_STRESS_breaking")
    mon = read_monitor("stress_STRESS_breaking")
    tm = [m["t"] for m in mon]
    cpu = [m["cpu"] for m in mon]
    ram = [m["ram_ws"] for m in mon]

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12.5, 9.5), sharex=True, dpi=180)
    events_x = [
        (36, C_AMBER, "SLO Breach\n(36s, 150 VU)"),
        (71, C_RED, "Breaking Point\n(71s, 300 VU)"),
        (155, "#7f1d1d", "AUTO-STOP\n(155s, 1.200 VU)"),
    ]
    for ax in (ax1, ax2, ax3):
        for ex, ecol, _ in events_x:
            ax.axvline(ex, color=ecol, linestyle="--", linewidth=1.4, alpha=0.85)

    # Row 1: VUs & RPS
    ax1_r = ax1.twinx()
    l1 = ax1.plot(h["t"], h["vus"], color=C_SLATE, linewidth=2.2, label="Active VUs")
    l2 = ax1_r.plot(h["t"], h["rps"], color=C_TEAL, linewidth=2.0, label="RPS (req/s)")
    ax1_r.axhline(106, color=C_TEAL, linestyle=":", linewidth=1.2, label="Trần RPS (~106 req/s)")
    ax1.set_ylabel("Active VUs", color=C_SLATE)
    ax1_r.set_ylabel("Throughput (req/s)", color=C_TEAL)
    ax1.set_title("Tăng bậc VUs (50 → 1.200) vs Trần thông lượng RPS (~106 req/s rồi quay đầu giảm)")
    for ex, ecol, elbl in events_x:
        if ex > 130:
            ax1.text(ex - 2.0, 1240, elbl, fontsize=8, fontweight="bold", color=ecol, va="top", ha="right")
        else:
            ax1.text(ex + 1.5, 1240, elbl, fontsize=8, fontweight="bold", color=ecol, va="top", ha="left")
    ax1.set_ylim(0, 1320)
    ax1.legend(l1 + l2 + [ax1_r.get_lines()[1]], [l.get_label() for l in l1 + l2 + [ax1_r.get_lines()[1]]], loc="upper left", fontsize=8.3)

    # Row 2: p50 / p95 / p99
    ax2.plot(h["t"], h["p50"], color=C_TEAL, linewidth=1.7, label="p50 (ms)")
    ax2.plot(h["t"], h["p95"], color=C_AMBER, linewidth=2.3, label="p95 (ms)")
    ax2.plot(h["t"], h["p99"], color=C_RED, linewidth=1.8, alpha=0.9, label="p99 (ms)")
    ax2.axhline(500, color=C_AMBER, linestyle=":", linewidth=1.2, label="SLO = 500 ms")
    ax2.axhline(2000, color=C_RED, linestyle="--", linewidth=1.2, label="Ngưỡng điểm gãy = 2.000 ms")
    ax2.set_ylabel("Độ trễ (ms)")
    ax2.set_title("Độ trễ p50 / p95 / p99 bùng nổ sau điểm gãy 300 VU (lên tới p99 = 14.000 ms)")
    ax2.legend(loc="upper left", fontsize=8.3, ncol=2)

    # Row 3: CPU & RAM
    ax3_r = ax3.twinx()
    lc = ax3.plot(tm, cpu, color=C_BLUE, linewidth=1.9, label="Node CPU (% 1 nhân)")
    h_cpu = ax3.axhline(100, color=C_BLUE, linestyle=":", linewidth=1.2, label="Bão hòa 1 nhân (100%)")
    lr = ax3_r.plot(tm, ram, color=C_PURPLE, linewidth=2.3, label="Node RAM (MB)")
    h_ram = ax3_r.axhline(300, color=C_PURPLE, linestyle="--", linewidth=1.2, label="SLO RAM = 300 MB")
    ax3.set_xlabel("Thời gian chạy (giây)")
    ax3.set_ylabel("Node CPU (% 1 nhân)", color=C_BLUE)
    ax3_r.set_ylabel("Node RAM (MB)", color=C_PURPLE)
    ax3.set_ylim(0, 125)
    ax3_r.set_ylim(0, 1150)
    ax3.set_title("Node CPU bão hòa 100% liên tục & RAM phình gấp 11.4× (91.6 MB → 1.043.5 MB)")
    lines = lc + lr + [h_cpu, h_ram]
    ax3.legend(lines, [l.get_label() for l in lines], loc="upper left", fontsize=8.2, ncol=2)

    fig.suptitle("LT-03 Stress Test & Breaking Point (Profile STRESS: 5.005 sp, 2.000 users)", fontsize=13, fontweight="bold")
    fig.tight_layout()
    return save_chart(fig, ROOT / "stress_test" / "results" / "stress_chart.png")


# ============================================================================
# 5. Endurance / Soak Test (100 VUs, 5m, D1 with real writes)
# ============================================================================
def chart_endurance():
    h = read_history("endurance_D1_100vu_5m")
    mon = read_monitor("endurance_D1_100vu_5m")
    tm = [m["t"] for m in mon]
    cpu = [m["cpu"] for m in mon]
    ram = [m["ram_ws"] for m in mon]

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12.5, 6.8), sharex=True, dpi=180)
    ax1_r = ax1.twinx()
    l1 = ax1.plot(h["t"], h["p50"], color=C_TEAL, linewidth=1.5, label="p50 (ms)")
    l2 = ax1.plot(h["t"], h["p95"], color=C_AMBER, linewidth=2.0, label="p95 (ms)")
    l3 = ax1.plot(h["t"], h["p99"], color=C_RED, linewidth=1.4, alpha=0.8, label="p99 (ms)")
    l4 = ax1_r.plot(h["t"], h["rps"], color=C_SLATE, linewidth=1.5, alpha=0.7, label="RPS (req/s)")
    ax1.set_ylabel("Độ trễ (ms)")
    ax1_r.set_ylabel("Throughput (req/s)", color=C_SLATE)
    ax1.set_ylim(0, 60)
    ax1.set_title("Độ trễ p50/p95/p99 ổn định tuyệt đối (p95: 14ms → 13ms) dù ghi 1.389 đơn hàng thật")
    ax1.legend(l1 + l2 + l3 + l4, [l.get_label() for l in l1 + l2 + l3 + l4], loc="upper right", fontsize=8.3, ncol=2)

    ax2_r = ax2.twinx()
    lc = ax2.plot(tm, cpu, color=C_BLUE, linewidth=1.6, label="Node CPU (% 1 nhân)")
    ax2.axhline(80, color=C_BLUE, linestyle=":", linewidth=1.2, label="SLO CPU = 80%")
    lr = ax2_r.plot(tm, ram, color=C_PURPLE, linewidth=2.2, label="Node RAM (MB)")
    ax2_r.axhline(300, color=C_PURPLE, linestyle="--", linewidth=1.2, label="SLO RAM = 300 MB")
    ax2.set_xlabel("Thời gian chạy (giây)")
    ax2.set_ylabel("Node CPU (% 1 nhân)", color=C_BLUE)
    ax2_r.set_ylabel("Node RAM (MB)", color=C_PURPLE)
    ax2.set_ylim(0, 100)
    ax2_r.set_ylim(0, 330)
    ax2.set_title("CPU ổn định (~14%) & RAM đi ngang sau warm-up (~154 MB < 300 MB, không memory leak)")
    lines = lc + lr + [ax2.get_lines()[1], ax2_r.get_lines()[1]]
    ax2.legend(lines, [l.get_label() for l in lines], loc="upper right", fontsize=8.2, ncol=2)

    fig.suptitle("LT-05 Endurance / Soak Test (100 VU, 5 phút có ghi, Profile D1 — 18.012 reqs, 0% lỗi)", fontsize=13, fontweight="bold")
    fig.tight_layout()
    return save_chart(fig, ROOT / "endurance_test" / "results" / "endurance_chart.png")


if __name__ == "__main__":
    tasks = [
        ("Volume", chart_volume),
        ("Baseline", chart_baseline),
        ("Spike", chart_spike),
        ("Stress", chart_stress),
        ("Endurance", chart_endurance),
    ]
    for name, fn in tasks:
        try:
            out = fn()
            print(f"[OK] {name} -> {out.relative_to(ROOT)}")
        except FileNotFoundError as err:
            print(f"[Skip] Bỏ qua {name}: {err}")
