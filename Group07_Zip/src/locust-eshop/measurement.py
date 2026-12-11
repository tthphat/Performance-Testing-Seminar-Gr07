"""
Bộ ghi nhận số liệu & tự động xuất báo cáo cho Locust (Nhóm 07)
- Tách request theo từng giai đoạn (ramp_up / steady / ramp_down / drain)
- Tính phân vị p95/p99 (độ phân giải 1 ms), cửa sổ trượt 10s cho Stress Test
- Tự xuất báo cáo HTML (*_report.html) và JSON (*_metrics.json) vào thư mục results/ của từng kịch bản
"""
from collections import Counter, deque
import json
import logging
import math
import os
from pathlib import Path
import time

logger = logging.getLogger("eshop.measurement")


class Bucket:
    def __init__(self):
        self.times = Counter()
        self.requests = self.failures = 0

    def add(self, ms, failed):
        self.requests += 1
        self.failures += bool(failed)
        self.times[max(0, round(ms or 0))] += 1

    def result(self):
        def percentile(q):
            target = math.ceil(self.requests * q)
            seen = 0
            for ms, count in sorted(self.times.items()):
                seen += count
                if seen >= target:
                    return ms
            return None
        return {"requests": self.requests, "failures": self.failures,
                "error_pct": 100 * self.failures / self.requests if self.requests else None,
                "p95_ms": percentile(.95), "p99_ms": percentile(.99)}


class Window:
    def __init__(self, seconds=10):
        self.seconds = seconds
        self.samples = deque()

    def add(self, now, ms, failed):
        self.samples.append((now, ms, failed))
        self.expire(now)

    def expire(self, now):
        while self.samples and self.samples[0][0] <= now - self.seconds:
            self.samples.popleft()

    def result(self, now):
        self.expire(now)
        bucket = Bucket()
        for _, ms, failed in self.samples:
            bucket.add(ms, failed)
        return bucket.result()


def phase_for(scenario, elapsed, duration):
    if elapsed >= duration:
        return "drain"
    ramp = min(30, max(5, duration // 10))
    if scenario == "baseline":
        return "ramp_up" if elapsed < ramp else "ramp_down" if elapsed >= duration-ramp else "steady"
    if scenario == "endurance":
        return "ramp_up" if elapsed < ramp else "steady"
    if scenario == "volume":
        return "warmup" if elapsed < min(30, duration / 5) else "steady"
    if scenario == "spike":
        for end, phase in [(60, "baseline"), (90, "surge"), (210, "peak"), (240, "ramp_down"), (300, "recovery")]:
            if elapsed < end:
                return phase
    return "flow"


def assess(scenario, result, p95_limit=500, error_limit=1):
    limits = {"p95_limit_ms": p95_limit, "error_limit_pct": error_limit}
    if result.get("requests", 0) < 30:
        return dict(status="INSUFFICIENT_DATA", **limits)
    if scenario in ("stress", "spike"):
        return dict(status="OBSERVATION", **limits)
    return dict(status="PASS" if result["p95_ms"] <= p95_limit and result["error_pct"] <= error_limit else "FAIL", **limits)


recent = Window(10)
phase_override = None
stress_events = []
_started = None
_stopped = None
_buckets = {}
_all = Bucket()
_scenario = None
_duration = 0
_locustfile_path = None
_saved_for_run = False


def _default_results_dir():
    if _locustfile_path is not None:
        return _locustfile_path.parent / "results"
    return Path(__file__).resolve().parent / "results"


def _export_reports(environment):
    global _saved_for_run
    if _started is None or _saved_for_run:
        return
    _saved_for_run = True

    phases = {name: bucket.result() for name, bucket in _buckets.items()}
    measured = phases.get("steady", {}) if _scenario in ("baseline", "volume", "endurance") else _all.result()
    verdict = assess(_scenario, measured,
                     float(os.environ.get("LOCUST_SLO_P95_MS", "500")),
                     float(os.environ.get("LOCUST_SLO_ERROR_PCT", "1")))
    report = {"scenario": _scenario, "total": _all.result(), "phases": phases,
              "assessment": verdict, "assessment_phase": "steady" if _scenario in ("baseline", "volume", "endurance") else "all",
              "active_seconds": (_stopped or time.monotonic()) - _started,
              "drain_seconds": time.monotonic() - (_stopped or time.monotonic()),
              "stress_events": stress_events,
              "phase_assignment": "request completion time; percentile histogram rounded to 1ms"}

    stem = _locustfile_path.stem if _locustfile_path is not None else (_scenario or "locust")
    results_dir = _default_results_dir()
    results_dir.mkdir(parents=True, exist_ok=True)

    json_path = Path(os.environ["LOCUST_FINAL_JSON"]) if os.environ.get("LOCUST_FINAL_JSON") else (results_dir / f"{stem}_metrics.json")
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    logger.info("[Report] Saved metrics JSON: %s (SLO=%s)", json_path, verdict["status"])

    opts = getattr(environment, "parsed_options", None)
    if not getattr(opts, "html_file", None):
        try:
            from locust.html import get_html_report
            html_path = results_dir / f"{stem}_report.html"
            html_path.write_text(get_html_report(environment), encoding="utf-8")
            logger.info("[Report] Saved HTML report: %s", html_path)
        except Exception as err:
            logger.warning("[Report] Could not save HTML report: %s", err)

    if verdict["status"] in ("FAIL", "INSUFFICIENT_DATA"):
        environment.process_exit_code = environment.process_exit_code or 2


def install(events):
    @events.test_start.add_listener
    def start(environment, **kwargs):
        global _started, _stopped, _buckets, _all, recent, _scenario, _duration, phase_override, _locustfile_path, _saved_for_run
        _started, _stopped, _saved_for_run = time.monotonic(), None, False
        from locust.runners import MasterRunner, WorkerRunner
        if isinstance(environment.runner, (MasterRunner, WorkerRunner)):
            _started = None
            return
        _buckets, _all, recent = {}, Bucket(), Window(10)
        phase_override = None
        stress_events.clear()
        _locustfile_path = Path(str(environment.parsed_options.locustfile)).resolve()
        name = _locustfile_path.stem
        _scenario = "baseline" if "baseline" in name else name.replace("_test", "")
        defaults = {"baseline": 300, "volume": 300, "endurance": 1800, "spike": 300, "smoke": 20}
        _duration = int(os.environ.get(f"LOCUST_{_scenario.upper()}_SECONDS", defaults.get(_scenario, 10**9)))

    @events.request.add_listener
    def request(response_time=None, exception=None, **kwargs):
        if _started is None:
            return
        now = time.monotonic()
        failed = exception is not None
        recent.add(now, response_time, failed)
        _all.add(response_time, failed)
        phase = "drain" if _stopped is not None else phase_override or phase_for(_scenario, now - _started, _duration)
        _buckets.setdefault(phase, Bucket()).add(response_time, failed)

    @events.test_stopping.add_listener
    def stopping(**kwargs):
        global _stopped
        _stopped = time.monotonic()

    @events.test_stop.add_listener
    def on_test_stop(environment, **kwargs):
        if getattr(environment, "web_ui", None) is not None:
            _export_reports(environment)

    @events.quitting.add_listener
    def finish(environment, **kwargs):
        _export_reports(environment)
