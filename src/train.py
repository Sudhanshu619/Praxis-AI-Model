"""Train a lightweight Random Forest on the synthetic dataset.

Run:  python src/train.py      (requires: scikit-learn, pandas, joblib)
"""
import json

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from config import (CATEGORICAL_FEATURES, DATA_PATH, LABELS, METRICS_PATH,
                    MODEL_PATH, NUMERIC_FEATURES, TARGET)


def main():
    df = pd.read_csv(DATA_PATH, comment="#")
    X = df[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    y = df[TARGET]
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    pre = ColumnTransformer([
        ("subject", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
    ], remainder="passthrough")
    model = Pipeline([
        ("pre", pre),
        ("rf", RandomForestClassifier(n_estimators=100, max_depth=8, random_state=42, n_jobs=1)),
    ])
    model.fit(X_tr, y_tr)

    pred = model.predict(X_te)
    acc = accuracy_score(y_te, pred)
    train_acc = accuracy_score(y_tr, model.predict(X_tr))
    report = classification_report(y_te, pred, labels=LABELS, output_dict=True, zero_division=0)
    cm = confusion_matrix(y_te, pred, labels=LABELS)
    cv = cross_val_score(model, X, y, cv=StratifiedKFold(5, shuffle=True, random_state=42),
                         scoring="accuracy")

    print(f"Rows: train={len(X_tr)} test={len(X_te)} (80/20, stratified, seed 42)")
    print(f"Train accuracy: {train_acc:.3f}")
    print(f"Test accuracy (synthetic data): {acc:.3f}")
    print(f"5-fold CV accuracy: {cv.mean():.3f} +/- {cv.std():.3f}")
    print(classification_report(y_te, pred, labels=LABELS, zero_division=0))
    print("Confusion matrix (rows=true, cols=pred), order:", LABELS)
    print(cm)

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH, compress=3)
    METRICS_PATH.write_text(json.dumps({
        "train_rows": len(X_tr), "test_rows": len(X_te),
        "train_accuracy": train_acc, "test_accuracy": acc,
        "cv_accuracy_mean": float(cv.mean()), "cv_accuracy_std": float(cv.std()),
        "labels": LABELS, "confusion_matrix": cm.tolist(), "report": report,
        "note": "Synthetic data only; not indicative of real-world performance."}, indent=2))
    print(f"Saved model to {MODEL_PATH}")


if __name__ == "__main__":
    main()
