from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from logsanitizer_cli.analyzer import analyze_submission


def test_analyze_submission_returns_a_report() -> None:
    report = analyze_submission(
        {
            "field_1": "We lose margin because review is manual and inconsistent.",
            "field_2": "This slows down delivery.",
            "field_3": "If ignored, bad proposals keep slipping out.",
            "field_4": "A great outcome is a repeatable review checklist.",
        }
    )

    assert report["overall_score"] > 0
    assert "scores" in report
    assert report["recommendations"]
