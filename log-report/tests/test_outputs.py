import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
EXPECTED_REPORT = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def test_report_exists():
    """The agent produced a report file."""
    assert REPORT_PATH.exists(), "no report.json found"


def test_report_is_valid_json_object():
    """The report file contains a JSON object."""
    with REPORT_PATH.open() as report_file:
        report = json.load(report_file)

    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_report_matches_expected_summary():
    """The report contains the expected traffic summary."""
    with REPORT_PATH.open() as report_file:
        report = json.load(report_file)

    assert report == EXPECTED_REPORT