import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from recommend import recommend  # noqa: E402


def test_low_attendance_flagged():
    recs = recommend(50, 80, 80, "Math", "Average")
    assert any("Attendance" in r for r in recs)


def test_needs_improvement_has_mentor_tip():
    recs = recommend(40, 30, 30, "Science", "Needs Improvement")
    assert any("mentor" in r for r in recs)


def test_good_student_gets_positive_note():
    recs = recommend(95, 90, 92, "English", "Good")
    assert any("Great work" in r for r in recs)


def test_always_returns_something():
    for cat in ("Good", "Average", "Needs Improvement"):
        assert recommend(80, 80, 80, "History", cat)
