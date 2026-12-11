"""
Kịch bản 5: Stress Test & Tìm điểm gãy (stress_test.py) - EShop Performance Testing (Nhóm 07)
- Profile dữ liệu: D1 (1,005 sản phẩm) và D2 (3,005 sản phẩm)
- Cấu hình mặc định: Tăng bậc 50 -> 150 -> 300 -> 500 -> 800 -> 1,200 VUs (giữ 60s mỗi bậc) -> Recovery 50 VUs
- Biến môi trường tùy chỉnh:
  LOCUST_STRESS_STAGE_SEC=60   (thời gian giữ mỗi bậc sau khi đạt đủ VU)
  LOCUST_MAX_VUS=1200          (mức VU tối đa)
  LOCUST_AUTO_STOP=1           (tự dừng khi quá tải nặng liên tục >= 20s)
"""
import logging
import os
import sys
import time
from pathlib import Path
from locust import LoadTestShape, between, events

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import measurement
from common import EShopUser, account_pool

logger = logging.getLogger("eshop.stress")

STAGE_SECONDS = int(os.environ.get("LOCUST_STRESS_STAGE_SEC", "60"))
RAMP_TIMEOUT = int(os.environ.get("LOCUST_STRESS_RAMP_TIMEOUT", "120"))
MAX_VUS = int(os.environ.get("LOCUST_MAX_VUS", "1200"))
AUTO_STOP = os.environ.get("LOCUST_AUTO_STOP", "1") == "1"

_RAW_STAGES = [
    (50, 25, "S1-Baseline"),
    (150, 30, "S2-Moderate"),
    (300, 40, "S3-High"),
    (500, 50, "S4-Heavy"),
    (800, 60, "S5-VeryHeavy"),
    (1200, 80, "S6-Extreme"),
    (1600, 100, "S7-BreakingPush"),
]
STAGES = [(min(v, MAX_VUS), r, lbl) for v, r, lbl in _RAW_STAGES if v <= MAX_VUS]
if not STAGES or STAGES[-1][0] < MAX_VUS:
    STAGES.append((MAX_VUS, 100, "S-Peak"))
STAGES.append((min(50, MAX_VUS), 100, "S-Recovery"))

_state = {
    "last_stage": None,
    "slo_breach": None,
    "breaking_point": None,
    "severe_since": None,
    "stopped_early": False,
}


class StressTestUser(EShopUser):
    abstract = False
    accounts = account_pool(MAX_VUS)
    wait_time = between(0.2, 0.8)
    stagger_login_max = 1.0
    checkout_step_pause = (0.05, 0.15)


class StressTestShape(LoadTestShape):
    stage_index = 0
    stage_started = None
    hold_started = None

    def _inspect_health(self, elapsed, stage_label):
        runner = self.runner
        if runner is None or runner.stats is None:
            return False
        total = runner.stats.total
        window = measurement.recent.result(time.monotonic())
        if window["requests"] < 30:
            _state["severe_since"] = None
            return False

        p50 = total.get_response_time_percentile(0.50) or 0
        p95 = window["p95_ms"]
        p99 = total.get_response_time_percentile(0.99) or 0
        rps = total.current_rps
        fail_pct = window["error_pct"]
        users = runner.user_count

        if _state["last_stage"] != stage_label:
            _state["last_stage"] = stage_label
            logger.info(
                "[STRESS %s @ %ds] VUs=%d | RPS=%.1f | p50=%.0fms p95=%.0fms p99=%.0fms | err=%.2f%%",
                stage_label, int(elapsed), users, rps, p50, p95, p99, fail_pct,
            )

        if _state["slo_breach"] is None and (p95 > 500 or fail_pct > 1.0):
            _state["slo_breach"] = {
                "time_s": int(elapsed), "stage": stage_label, "vus": users,
                "rps": round(rps, 1), "p95_ms": round(p95, 1), "err_pct": round(fail_pct, 2),
            }
            logger.warning("[SLO BREACH] %s", _state["slo_breach"])
            measurement.stress_events.append(dict(kind="slo_breach", window_seconds=10, **_state["slo_breach"]))

        if _state["breaking_point"] is None and (p95 > 2000 or fail_pct > 5.0):
            _state["breaking_point"] = {
                "time_s": int(elapsed), "stage": stage_label, "vus": users,
                "rps": round(rps, 1), "p95_ms": round(p95, 1), "err_pct": round(fail_pct, 2),
            }
            logger.error("[BREAKING POINT DETECTED] %s", _state["breaking_point"])
            measurement.stress_events.append(dict(kind="breaking_point", window_seconds=10, **_state["breaking_point"]))

        if AUTO_STOP and stage_label != "S-Recovery":
            if p95 > 5000 or fail_pct > 15.0:
                if _state["severe_since"] is None:
                    _state["severe_since"] = elapsed
                elif elapsed - _state["severe_since"] >= 20:
                    _state["stopped_early"] = True
                    measurement.stress_events.append(dict(kind="auto_stop", time_s=elapsed, vus=users, p95_ms=p95, error_pct=fail_pct))
                    logger.error(
                        "[AUTO-STOP] Severe saturation sustained >=20s (VUs=%d, p95=%.0fms, err=%.2f%%).",
                        users, p95, fail_pct,
                    )
                    return True
            else:
                _state["severe_since"] = None
        return False

    def tick(self):
        elapsed = self.get_run_time()
        if self.stage_index >= len(STAGES):
            return None
        target_vus, spawn_rate, label = STAGES[self.stage_index]
        if self.stage_started is None:
            self.stage_started = elapsed
        reached = self.runner is not None and self.runner.user_count == target_vus
        if reached and self.hold_started is None:
            self.hold_started = elapsed
            measurement.stress_events.append(dict(kind="target_reached", stage=label, time_s=elapsed, vus=target_vus))
        if not reached:
            self.hold_started = None
        measurement.phase_override = label + ("/hold" if reached else "/ramp")
        if self._inspect_health(elapsed, label):
            return None
        if self.hold_started is not None and elapsed-self.hold_started >= STAGE_SECONDS:
            self.stage_index += 1
            self.stage_started = self.hold_started = None
            return self.tick()
        if self.hold_started is None and elapsed-self.stage_started >= RAMP_TIMEOUT:
            measurement.stress_events.append(dict(kind="target_not_sustained", stage=label, time_s=elapsed, target=target_vus))
            logger.error("[AUTO-STOP] Target %s not sustained within %ss", target_vus, RAMP_TIMEOUT)
            return None
        return (target_vus, spawn_rate)


@events.quitting.add_listener
def log_breaking_point_summary(environment, **_kwargs):
    total = environment.stats.total
    logger.info("================ STRESS TEST SUMMARY ================")
    logger.info(
        "Requests=%d | Failures=%d (%.2f%%) | Avg=%.1fms | p50=%.0fms | p95=%.0fms | p99=%.0fms",
        total.num_requests, total.num_failures, total.fail_ratio * 100.0,
        total.avg_response_time,
        total.get_response_time_percentile(0.50) or 0,
        total.get_response_time_percentile(0.95) or 0,
        total.get_response_time_percentile(0.99) or 0,
    )
    logger.info("First SLO breach (p95>500ms or err>1%%): %s", _state["slo_breach"] or "None")
    logger.info("Breaking point (p95>2000ms or err>5%%):  %s", _state["breaking_point"] or "Not reached")
    logger.info("=====================================================")
