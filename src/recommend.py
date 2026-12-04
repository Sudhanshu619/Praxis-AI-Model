"""Rule-based recommendation engine (no ML, no third-party dependencies)."""
from typing import List

SUBJECT_TIPS = {
    "Math": "Practice a few problems daily and review worked examples of mistakes.",
    "Science": "Connect concepts to experiments and summarise each chapter in diagrams.",
    "English": "Read a short passage daily and write a brief summary or response.",
    "History": "Build timelines and explain events in your own words.",
    "Computer Science": "Code small exercises regularly and debug them step by step.",
}


def recommend(attendance: float, quiz_score: float, assignment_score: float,
              subject: str, category: str) -> List[str]:
    """Return a list of recommendations from simple, transparent rules."""
    recs: List[str] = []

    if attendance < 75:
        recs.append("Attendance is low (<75%): aim to attend every class and catch up on missed sessions.")
    if quiz_score < 60:
        recs.append("Quiz scores are low (<60): do short revision sessions and practice quizzes before tests.")
    if assignment_score < 60:
        recs.append("Assignment scores are low (<60): start earlier and ask for feedback on drafts.")
    if quiz_score >= 70 and assignment_score < 60:
        recs.append("Quizzes are fine but assignments lag: focus on completing and submitting work on time.")
    if assignment_score >= 70 and quiz_score < 60:
        recs.append("Assignments are fine but quizzes lag: practise recall and timed questions.")

    if category == "Needs Improvement":
        recs.append("Consider a weekly check-in with a teacher or mentor and a small study group.")
        recs.append(f"{subject} tip: {SUBJECT_TIPS.get(subject, 'Review the basics regularly.')}")
    elif category == "Average":
        if not recs:
            recs.append("Steady progress: target your weakest area to move up to Good.")
        recs.append(f"{subject} tip: {SUBJECT_TIPS.get(subject, 'Review the basics regularly.')}")
    else:  # Good
        recs.append("Great work! Try extension or peer-tutoring activities to deepen understanding.")
        if min(attendance, quiz_score, assignment_score) < 75:
            recs.append("Keep all three areas above 75 to stay consistently strong.")

    return recs
