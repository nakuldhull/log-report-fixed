import json
from pathlib import Path


def test_report_exists():
    assert Path("/app/report.json").exists(), "report.json missing"


def test_report_contents():
    report = json.loads(
        Path("/app/report.json").read_text()
    )

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"