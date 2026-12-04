"""Shared constants for StudentLearningAI (demo project, synthetic data only)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "synthetic_students.csv"
MODEL_PATH = ROOT / "models" / "student_model.joblib"
METRICS_PATH = ROOT / "models" / "metrics.json"

SUBJECTS = ["Math", "Science", "English", "History", "Computer Science"]
LABELS = ["Good", "Average", "Needs Improvement"]
NUMERIC_FEATURES = ["attendance", "quiz_score", "assignment_score"]
CATEGORICAL_FEATURES = ["subject"]
TARGET = "performance"

DISCLAIMER = (
    "Demo only: trained on a small SYNTHETIC dataset. Not real student data and "
    "not integrated into any Praxis production system."
)
