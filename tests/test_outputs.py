import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    return json.loads(REPORT.read_text())


def test_report_is_valid_json():
    """Success criterion 1: a report is saved at /app/report.json and is valid JSON."""
    assert REPORT.exists(), "no /app/report.json found"
    load_report()  # raises if not parseable JSON


def test_total_requests():
    """Success criterion 2: total_requests equals the number of log lines (6)."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IPs (3)."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Success criterion 4: top_path is the most-requested path (/index.html)."""
    assert load_report()["top_path"] == "/index.html"