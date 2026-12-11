"""
Script vẽ biểu đồ hiệu năng PNG (CPU, RAM, RPS, p50/p95/p99)
từ các file CSV kết quả của Locust và monitor_sut.ps1 trong từng thư mục kịch bản.
"""
import csv
import json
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


def save_chart(fig, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path)
    plt.close(fig)
    return path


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


def read_metrics(filename):
    try:
        return json.loads(find_result_file(filename).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None


# ============================================================================
# 1. Volume Sweep (D0 -> D1 -> D2 -> D3 @ 100 VUs, 5 phút)
# ============================================================================
def chart_volume():
    profiles = [
        ("D0\n(5 sp)", "volume_D0"),
        ("D1\n(1.005 sp)", "volume_D1"),
        ("D2\n(3.005 sp)", "volume_D2"),
        ("D3\n(5.005 sp)", "volume_D3"),
    ]
    labels, p50s, p95s, p99s = [], [], [], []
    mon_x, cpus, rams = [], [], []
    for idx, (lbl, run) in enumerate(profiles):
        labels.append(lbl)
        agg = [r for r in read_stats(run) if r["Name"] == "Aggregated"][0]
        p50s.append(float(agg["50%"]))
        p95s.append(float(agg["95%"]))
        p99s.append(float(agg["99%"]))
        try:
            mon = read_monitor(run)
            if mon:
                mon_x.append(idx)
                cpus.append(statistics.mean(m["cpu"] for m in mon))
                rams.append(max(m["ram_ws"] for m in mon))
        except FileNotFoundError:
            pass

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
            ax1.text(bar.get_x() + bar.get_width() / 2, h + max(p99s) * 0.015, f"{h:.0f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels)
    ax1.set_ylabel("Độ trễ phản hồi (ms)")
    ax1.set_ylim(0, max(max(p99s) * 1.18, 600))
    ax1.set_title("Độ trễ p50 / p95 / p99 theo kích thước Catalog (100 VU)")
    ax1.legend(loc="upper left", fontsize=8.5)

    ax2_r = ax2.twinx()
    l1 = ax2.plot(mon_x, cpus, marker="o", linewidth=2.4, color=C_BLUE, label="Node CPU avg (% 1 nhân)")
    h_cpu = ax2.axhline(80, color=C_BLUE, linestyle=":", linewidth=1.2, label="SLO CPU = 80% (1 nhân)")
    l2 = ax2_r.plot(mon_x, rams, marker="s", linewidth=2.4, color=C_PURPLE, label="Node RAM peak (MB)")
    h_ram = ax2_r.axhline(300, color=C_PURPLE, linestyle="--", linewidth=1.2, label="SLO RAM = 300 MB")
    for xi, c, r in zip(mon_x, cpus, rams):
        ax2.annotate(f"{c:.1f}%", (xi, c), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8.5, color=C_BLUE, fontweight="bold")
        ax2_r.annotate(f"{r:.0f} MB", (xi, r), textcoords="offset points", xytext=(0, -14), ha="center", fontsize=8.5, color=C_PURPLE, fontweight="bold")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels)
    ax2.set_ylabel("Node CPU (% của 1 nhân)", color=C_BLUE)
    ax2_r.set_ylabel("Node RAM Working Set (MB)", color=C_PURPLE)
    ax2.set_ylim(0, max(max(cpus, default=100) * 1.2, 118))
    ax2_r.set_ylim(0, max(max(rams, default=300) * 1.25, 340))
    ax2.set_title("CPU & RAM tiến trình Node.js theo kích thước Catalog")
    lines = l1 + l2 + [h_cpu, h_ram]
    ax2.legend(lines, [l.get_label() for l in lines], loc="upper left", fontsize=8.2)

    fig.suptitle("Volume Sweep — Ảnh hưởng của khối lượng dữ liệu tại tải cố định 100 VU (5 phút/mức)", fontsize=13, fontweight="bold")
    fig.tight_layout()
    return save_chart(fig, ROOT / "volume_test" / "results" / "volume_chart.png")


# ============================================================================
# 2. Baseline Load (50 VUs, 5m, D1): Per-Endpoint Latency + CPU/RAM Timeline
# ============================================================================
def chart_baseline():
    all_stats = read_stats("baseline_D1_50vu_5m")
    agg = [r for r in all_stats if r["Name"] == "Aggregated"][0]
    stats = [r for r in all_stats if r["Name"] != "Aggregated"]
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
        ax1.text(v + max(p99s) * 0.02, y[i], f"{v:.0f} ms", va="center", fontsize=8, fontweight="bold", color="#92400e")
    ax1.set_yticks(y)
    ax1.set_yticklabels(names, fontsize=8.5)
    ax1.set_xlabel("Độ trễ phản hồi (ms) — SLO p95 < 500 ms")
    ax1.set_xlim(0, max(p99s) * 1.25)
    ax1.set_title("Độ trễ p50 / p95 / p99 theo từng Endpoint (Baseline 50 VU)")
    ax1.legend(loc="lower right", fontsize=8.5)

    ax2_r = ax2.twinx()
    l1 = ax2.plot(t, cpu, color=C_BLUE, linewidth=1.6, alpha=0.9, label="Node CPU (% 1 nhân)")
    h_cpu = ax2.axhline(80, color=C_BLUE, linestyle=":", linewidth=1.2, label="SLO CPU = 80%")
    l2 = ax2_r.plot(t, ram, color=C_PURPLE, linewidth=2.0, label="Node RAM (MB)")
    h_ram = ax2_r.axhline(300, color=C_PURPLE, linestyle="--", linewidth=1.2, label="SLO RAM = 300 MB")
    ax2.set_xlabel("Thời gian chạy (giây)")
    ax2.set_ylabel("Node CPU (% của 1 nhân)", color=C_BLUE)
    ax2_r.set_ylabel("Node RAM Working Set (MB)", color=C_PURPLE)
    ax2.set_ylim(0, max(max(cpu) * 1.2, 100))
    ax2_r.set_ylim(0, max(max(ram) * 1.2, 330))
    ax2.set_title(f"Tài nguyên Node.js trong Baseline (CPU TB {statistics.mean(cpu):.1f}%, RAM đỉnh {max(ram):.1f} MB)")
    lines = l1 + l2 + [h_cpu, h_ram]
    ax2.legend(lines, [l.get_label() for l in lines], loc="center right", fontsize=8.2)

    reqs = int(agg["Request Count"])
    fails = int(agg["Failure Count"])
    err_pct = (fails / reqs * 100) if reqs else 0.0
    fig.suptitle(f"Baseline Load (50 VU, 5 phút, Profile D1 — {reqs:,} reqs, {err_pct:.2f}% lỗi, p95 = {agg['95%']} ms)", fontsize=13, fontweight="bold")
    fig.tight_layout()
    return save_chart(fig, ROOT / "baseline_load_test" / "results" / "baseline_chart.png")


# ============================================================================
# 3. Spike Test (50 -> 500 VUs, 5m, D2): VUs/RPS, Latency, CPU/RAM by Phase
# ============================================================================
def chart_spike():
    all_stats = read_stats("spike_D2_50to500vu_5m")
    agg = [r for r in all_stats if r["Name"] == "Aggregated"][0]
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

    ax1_r = ax1.twinx()
    l1 = ax1.plot(h["t"], h["vus"], color=C_SLATE, linewidth=2.2, label="Active VUs")
    l2 = ax1_r.plot(h["t"], h["rps"], color=C_TEAL, linewidth=1.8, label="RPS (req/s)")
    ax1.set_ylabel("Active VUs", color=C_SLATE)
    ax1_r.set_ylabel("Throughput (req/s)", color=C_TEAL)
    ax1.set_title("Lưu lượng người dùng (VUs) & Thông lượng (RPS) qua 5 pha")
    for lo, hi, _, lbl in phases:
        ax1.text((lo + hi) / 2, 535, lbl, ha="center", va="top", fontsize=8.5, fontweight="bold", color="#334155")
    ax1.set_ylim(0, 580)
    ax1.legend(l1 + l2, [l.get_label() for l in l1 + l2], loc="upper left", fontsize=8.5)

    ax2.plot(h["t"], h["p50"], color=C_TEAL, linewidth=1.6, label="p50 (ms)")
    ax2.plot(h["t"], h["p95"], color=C_AMBER, linewidth=2.2, label="p95 (ms)")
    ax2.plot(h["t"], h["p99"], color=C_RED, linewidth=1.6, alpha=0.85, label="p99 (ms)")
    ax2.axhline(500, color=C_RED, linestyle="--", linewidth=1.3, label="SLO p95 = 500 ms")
    ax2.set_ylabel("Độ trễ (ms)")
    ax2.set_title(f"Độ trễ p50 / p95 / p99 qua các pha (Tổng p95 = {agg['95%']} ms)")
    ax2.legend(loc="upper left", fontsize=8.5, ncol=2)

    ax3_r = ax3.twinx()
    lc = ax3.plot(tm, cpu, color=C_BLUE, linewidth=1.8, label="Node CPU (% 1 nhân)")
    h_cpu = ax3.axhline(100, color=C_BLUE, linestyle=":", linewidth=1.2, label="Bão hòa 1 nhân (100%)")
    lr = ax3_r.plot(tm, ram, color=C_PURPLE, linewidth=2.0, label="Node RAM (MB)")
    h_ram = ax3_r.axhline(300, color=C_PURPLE, linestyle="--", linewidth=1.2, label="SLO RAM = 300 MB")
    ax3.set_xlabel("Thời gian chạy (giây)")
    ax3.set_ylabel("Node CPU (% 1 nhân)", color=C_BLUE)
    ax3_r.set_ylabel("Node RAM (MB)", color=C_PURPLE)
    ax3.set_ylim(0, max(max(cpu) * 1.15, 125))
    ax3_r.set_ylim(0, max(max(ram) * 1.15, 350))
    ax3.set_title(f"CPU (đỉnh {max(cpu):.1f}%) & RAM (đỉnh {max(ram):.1f} MB → cuối {ram[-1]:.1f} MB)")
    lines = lc + lr + [h_cpu, h_ram]
    ax3.legend(lines, [l.get_label() for l in lines], loc="upper left", fontsize=8.2, ncol=2)

    reqs = int(agg["Request Count"])
    fails = int(agg["Failure Count"])
    err_pct = (fails / reqs * 100) if reqs else 0.0
    fig.suptitle(f"Spike Test (50 → 500 VU trong 30s, Profile D2 — {reqs:,} reqs, {err_pct:.2f}% lỗi)", fontsize=13, fontweight="bold")
    fig.tight_layout()
    return save_chart(fig, ROOT / "spike_test" / "results" / "spike_chart.png")


# ============================================================================
# 4. Stress Test & Breaking Point (D1 & D2)
# ============================================================================
def _chart_stress_one(run_name, profile_label, out_filename):
    all_stats = read_stats(run_name)
    agg = [r for r in all_stats if r["Name"] == "Aggregated"][0]
    h = read_history(run_name)
    mon = read_monitor(run_name)
    metrics = read_metrics(f"{run_name}_metrics.json") or {}
    tm = [m["t"] for m in mon]
    cpu = [m["cpu"] for m in mon]
    ram = [m["ram_ws"] for m in mon]

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12.5, 9.5), sharex=True, dpi=180)
    events_x = []
    for ev in metrics.get("stress_events", []):
        kind = ev.get("kind")
        if kind == "slo_breach":
            events_x.append((ev["time_s"], C_AMBER, f"SLO Breach\n({int(ev['time_s'])}s, {ev['vus']} VU)"))
        elif kind == "breaking_point":
            events_x.append((ev["time_s"], C_RED, f"Breaking Point\n({int(ev['time_s'])}s, {ev['vus']} VU)"))
        elif kind == "auto_stop":
            events_x.append((ev["time_s"], "#7f1d1d", f"AUTO-STOP\n({int(ev['time_s'])}s, {ev['vus']} VU)"))

    max_vu = max(max(h["vus"], default=500), 500)
    max_t = max(max(h["t"], default=1), 1)
    for ax in (ax1, ax2, ax3):
        for ex, ecol, _ in events_x:
            ax.axvline(ex, color=ecol, linestyle="--", linewidth=1.4, alpha=0.85)

    ax1_r = ax1.twinx()
    l1 = ax1.plot(h["t"], h["vus"], color=C_SLATE, linewidth=2.2, label="Active VUs")
    l2 = ax1_r.plot(h["t"], h["rps"], color=C_TEAL, linewidth=2.0, label="RPS (req/s)")
    peak_rps = max(h["rps"], default=0)
    h_rps = ax1_r.axhline(peak_rps, color=C_TEAL, linestyle=":", linewidth=1.2, label=f"Đỉnh RPS (~{peak_rps:.0f} req/s)")
    ax1.set_ylabel("Active VUs", color=C_SLATE)
    ax1_r.set_ylabel("Throughput (req/s)", color=C_TEAL)
    ax1.set_title(f"Tăng bậc VUs (đỉnh {max_vu:.0f} VU) vs Thông lượng RPS (đỉnh {peak_rps:.1f} req/s)")
    for ex, ecol, elbl in events_x:
        if ex > max_t * 0.82:
            ax1.text(ex - max_t * 0.01, max_vu * 1.07, elbl, fontsize=8, fontweight="bold", color=ecol, va="top", ha="right")
        else:
            ax1.text(ex + max_t * 0.01, max_vu * 1.07, elbl, fontsize=8, fontweight="bold", color=ecol, va="top", ha="left")
    ax1.set_ylim(0, max_vu * 1.15)
    ax1.legend(l1 + l2 + [h_rps], [l.get_label() for l in l1 + l2 + [h_rps]], loc="upper left", fontsize=8.3)

    ax2.plot(h["t"], h["p50"], color=C_TEAL, linewidth=1.7, label="p50 (ms)")
    ax2.plot(h["t"], h["p95"], color=C_AMBER, linewidth=2.3, label="p95 (ms)")
    ax2.plot(h["t"], h["p99"], color=C_RED, linewidth=1.8, alpha=0.9, label="p99 (ms)")
    ax2.axhline(500, color=C_AMBER, linestyle=":", linewidth=1.2, label="SLO = 500 ms")
    ax2.axhline(2000, color=C_RED, linestyle="--", linewidth=1.2, label="Ngưỡng điểm gãy = 2.000 ms")
    ax2.set_ylabel("Độ trễ (ms)")
    ax2.set_title(f"Độ trễ p50 / p95 / p99 theo từng bậc tải (Tổng p95 = {agg['95%']} ms, p99 = {agg['99%']} ms)")
    ax2.legend(loc="upper left", fontsize=8.3, ncol=2)

    ax3_r = ax3.twinx()
    lc = ax3.plot(tm, cpu, color=C_BLUE, linewidth=1.9, label="Node CPU (% 1 nhân)")
    h_cpu = ax3.axhline(100, color=C_BLUE, linestyle=":", linewidth=1.2, label="Bão hòa 1 nhân (100%)")
    lr = ax3_r.plot(tm, ram, color=C_PURPLE, linewidth=2.3, label="Node RAM (MB)")
    h_ram = ax3_r.axhline(300, color=C_PURPLE, linestyle="--", linewidth=1.2, label="SLO RAM = 300 MB")
    ax3.set_xlabel("Thời gian chạy (giây)")
    ax3.set_ylabel("Node CPU (% 1 nhân)", color=C_BLUE)
    ax3_r.set_ylabel("Node RAM (MB)", color=C_PURPLE)
    ax3.set_ylim(0, max(max(cpu) * 1.15, 125))
    ax3_r.set_ylim(0, max(max(ram) * 1.15, 350))
    ax3.set_title(f"Node CPU (đỉnh {max(cpu):.1f}%) & RAM ({ram[0]:.1f} MB → đỉnh {max(ram):.1f} MB → cuối {ram[-1]:.1f} MB)")
    lines = lc + lr + [h_cpu, h_ram]
    ax3.legend(lines, [l.get_label() for l in lines], loc="upper left", fontsize=8.2, ncol=2)

    reqs = int(agg["Request Count"])
    fails = int(agg["Failure Count"])
    err_pct = (fails / reqs * 100) if reqs else 0.0
    fig.suptitle(f"Stress Test & Breaking Point ({profile_label} — {reqs:,} reqs, {err_pct:.2f}% lỗi)", fontsize=13, fontweight="bold")
    fig.tight_layout()
    return save_chart(fig, ROOT / "stress_test" / "results" / out_filename)


def chart_stress_d1():
    return _chart_stress_one("stress_D1", "Profile D1: 1.005 sp, 1.500 users", "stress_D1_chart.png")


def chart_stress_d2():
    return _chart_stress_one("stress_D2", "Profile D2: 3.005 sp, 1.500 users", "stress_D2_chart.png")


# ============================================================================
# 5. Endurance / Soak Test (100 VUs, 30m, D1 with real writes)
# ============================================================================
def chart_endurance():
    run_name = "endurance_D1_100vu_30m"
    all_stats = read_stats(run_name)
    agg = [r for r in all_stats if r["Name"] == "Aggregated"][0]
    h = read_history(run_name)
    mon = read_monitor(run_name)
    tm = [m["t"] for m in mon]
    cpu = [m["cpu"] for m in mon]
    ram = [m["ram_ws"] for m in mon]

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12.5, 6.8), sharex=True, dpi=180)
    ax1_r = ax1.twinx()
    l1 = ax1.plot(h["t"], h["p50"], color=C_TEAL, linewidth=1.4, label="p50 (ms)")
    l2 = ax1.plot(h["t"], h["p95"], color=C_AMBER, linewidth=1.9, label="p95 (ms)")
    l3 = ax1.plot(h["t"], h["p99"], color=C_RED, linewidth=1.3, alpha=0.8, label="p99 (ms)")
    l4 = ax1_r.plot(h["t"], h["rps"], color=C_SLATE, linewidth=1.3, alpha=0.65, label="RPS (req/s)")
    ax1.set_ylabel("Độ trễ (ms)")
    ax1_r.set_ylabel("Throughput (req/s)", color=C_SLATE)
    ax1.set_ylim(0, max(max(h["p99"], default=100) * 1.2, 80))
    ax1.set_title(f"Độ trễ p50/p95/p99 & RPS suốt 30 phút (Tổng p95 = {agg['95%']} ms, p99 = {agg['99%']} ms)")
    ax1.legend(l1 + l2 + l3 + l4, [l.get_label() for l in l1 + l2 + l3 + l4], loc="upper right", fontsize=8.3, ncol=2)

    ax2_r = ax2.twinx()
    lc = ax2.plot(tm, cpu, color=C_BLUE, linewidth=1.5, label="Node CPU (% 1 nhân)")
    h_cpu = ax2.axhline(80, color=C_BLUE, linestyle=":", linewidth=1.2, label="SLO CPU = 80%")
    lr = ax2_r.plot(tm, ram, color=C_PURPLE, linewidth=2.0, label="Node RAM (MB)")
    h_ram = ax2_r.axhline(300, color=C_PURPLE, linestyle="--", linewidth=1.2, label="SLO RAM = 300 MB")
    ax2.set_xlabel("Thời gian chạy (giây)")
    ax2.set_ylabel("Node CPU (% 1 nhân)", color=C_BLUE)
    ax2_r.set_ylabel("Node RAM (MB)", color=C_PURPLE)
    ax2.set_ylim(0, max(max(cpu) * 1.2, 100))
    ax2_r.set_ylim(0, max(max(ram) * 1.2, 330))
    ax2.set_title(f"CPU TB {statistics.mean(cpu):.1f}% (đỉnh {max(cpu):.1f}%) & RAM ({ram[0]:.1f} MB → đỉnh {max(ram):.1f} MB → cuối {ram[-1]:.1f} MB)")
    lines = lc + lr + [h_cpu, h_ram]
    ax2.legend(lines, [l.get_label() for l in lines], loc="upper right", fontsize=8.2, ncol=2)

    reqs = int(agg["Request Count"])
    fails = int(agg["Failure Count"])
    err_pct = (fails / reqs * 100) if reqs else 0.0
    fig.suptitle(f"Endurance / Soak Test (100 VU, 30 phút có ghi, Profile D1 — {reqs:,} reqs, {err_pct:.2f}% lỗi)", fontsize=13, fontweight="bold")
    fig.tight_layout()
    return save_chart(fig, ROOT / "endurance_test" / "results" / "endurance_chart.png")


if __name__ == "__main__":
    tasks = [
        ("Volume", chart_volume),
        ("Baseline", chart_baseline),
        ("Spike", chart_spike),
        ("Stress D1", chart_stress_d1),
        ("Stress D2", chart_stress_d2),
        ("Endurance", chart_endurance),
    ]
    for name, fn in tasks:
        try:
            out = fn()
            print(f"[OK] {name} -> {out.relative_to(ROOT)}")
        except FileNotFoundError as err:
            print(f"[Skip] Bỏ qua {name}: {err}")
