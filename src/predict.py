"""Load the trained model and produce a prediction + recommendations."""
from functools import lru_cache

import pandas as pd
import joblib

from config import CATEGORICAL_FEATURES, MODEL_PATH, NUMERIC_FEATURES
from recommend import recommend


@lru_cache(maxsize=1)
def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model not found at {MODEL_PATH}. Run `python src/train.py` first.")
    return joblib.load(MODEL_PATH)


def predict(attendance: float, quiz_score: float, assignment_score: float, subject: str):
    """Return (category, {label: probability}, recommendations)."""
    model = load_model()
    X = pd.DataFrame([{
        "attendance": attendance, "quiz_score": quiz_score,
        "assignment_score": assignment_score, "subject": subject,
    }])[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    proba = model.predict_proba(X)[0]
    probs = {c: float(p) for c, p in zip(model.classes_, proba)}
    category = max(probs, key=probs.get)
    return category, probs, recommend(attendance, quiz_score, assignment_score, subject, category)
