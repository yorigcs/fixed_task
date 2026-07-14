"""Content checks for the generated report.

Values come straight from access.log: 6 requests, 3 unique IPs,
top path /index.html. One test per success criterion in instruction.md.
"""

import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def _load_report() -> dict:
    assert REPORT_PATH.exists(), f"{REPORT_PATH} was not created"
    assert REPORT_PATH.stat().st_size > 0, f"{REPORT_PATH} is empty"
    try:
        data = json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError(f"{REPORT_PATH} is not valid JSON: {exc}")
    assert isinstance(data, dict), (
        f"report must be a JSON object, got {type(data).__name__}"
    )
    return data


def test_report_is_valid_json_object():
    """Criterion 1: report.json exists and is a JSON object."""
    _load_report()


def test_total_requests():
    """Criterion 2: total_requests matches the number of log lines."""
    data = _load_report()
    assert "total_requests" in data, "missing key 'total_requests'"
    assert data["total_requests"] == EXPECTED["total_requests"], (
        f"total_requests: expected {EXPECTED['total_requests']}, "
        f"got {data['total_requests']!r}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips matches the distinct client IPs."""
    data = _load_report()
    assert "unique_ips" in data, "missing key 'unique_ips'"
    assert data["unique_ips"] == EXPECTED["unique_ips"], (
        f"unique_ips: expected {EXPECTED['unique_ips']}, "
        f"got {data['unique_ips']!r}"
    )


def test_top_path():
    """Criterion 4: top_path is the most-requested path."""
    data = _load_report()
    assert "top_path" in data, "missing key 'top_path'"
    assert data["top_path"] == EXPECTED["top_path"], (
        f"top_path: expected {EXPECTED['top_path']!r}, "
        f"got {data['top_path']!r}"
    )
