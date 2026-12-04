"""Generate a small, clearly SYNTHETIC student dataset (standard library only).

Every row is randomly generated. No real students are represented.
Run:  python src/generate_data.py
"""
import csv
import random

from config import DATA_PATH, SUBJECTS

# Small per-subject difficulty offset so `subject` carries some signal.
SUBJECT_OFFSET = {"Math": -4, "Science": -2, "English": 2, "History": 1, "Computer Science": 0}


def _clip(x: float, lo: float = 0.0, hi: float = 100.0) -> float:
    return max(lo, min(hi, x))


def label_from_score(score: float) -> str:
    if score >= 72:
        return "Good"
    if score >= 55:
        return "Average"
    return "Needs Improvement"


def generate(n: int = 600, seed: int = 42):
    rng = random.Random(seed)
    rows = []
    for _ in range(n):
        ability = rng.gauss(65, 15)  # latent "ability" drives all three inputs
        attendance = _clip(rng.gauss(ability + 10, 12))
        quiz = _clip(rng.gauss(ability, 12))
        assignment = _clip(rng.gauss(ability + 3, 12))
        subject = rng.choice(SUBJECTS)
        score = (0.25 * attendance + 0.40 * quiz + 0.35 * assignment
                 + SUBJECT_OFFSET[subject] + rng.gauss(0, 4))
        rows.append({
            "attendance": round(attendance, 1),
            "quiz_score": round(quiz, 1),
            "assignment_score": round(assignment, 1),
            "subject": subject,
            "performance": label_from_score(score),
        })
    return rows


def main():
    rows = generate()
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(DATA_PATH, "w", newline="", encoding="utf-8") as f:
        f.write("# SYNTHETIC DATA - randomly generated for demo purposes; no real students.\n")
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {len(rows)} synthetic rows to {DATA_PATH}")


if __name__ == "__main__":
    main()
