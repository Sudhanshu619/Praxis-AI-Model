---
title: Student Learning Recommendation (Demo)
emoji: 📚
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 6.33.0
python_version: "3.12"
app_file: app.py
pinned: false
---

# StudentLearningAI

A small, CPU-friendly demo that predicts a student's performance category
(**Good**, **Average**, **Needs Improvement**) from a few inputs and suggests
learning actions using a transparent rule-based engine.

> ## ⚠️ Demo disclaimer
> This is a standalone demonstration trained on a small **synthetic** dataset
> (randomly generated; **no real students or real data**). It is **not**
> integrated into any Praxis production system. Metrics reflect how well the
> model reproduces the rule used to generate the synthetic labels, **not**
> real-world accuracy. Do not use it to make decisions about real students.

## Screenshot
![StudentLearningAI dashboard showing student inputs, the predicted performance category, a demo-only model score and personalised learning recommendations](docs/screenshot.png)

*The Gradio dashboard running locally with the default inputs. All data shown comes from the synthetic demo model.*

## Features
- Random Forest classifier predicting one of three performance categories.
- Inputs: attendance (%), quiz score, assignment score, subject.
- Rule-based recommendations (no ML) that flag weak areas and add subject-specific tips.
- Simple Gradio web interface, runnable on CPU.
- Reproducible: synthetic data generator, training script and saved metrics included.

## Technologies
Python 3.12 · scikit-learn · pandas / NumPy · joblib · Gradio · pytest

## Project layout
```
app.py                 Gradio interface (also the Hugging Face Spaces entry point)
docs/screenshot.png    dashboard screenshot used in this README
src/config.py          paths and constants
src/generate_data.py   synthetic dataset generator (standard library only)
src/train.py           trains the Random Forest, saves model + metrics
src/predict.py         loads the model, predicts, adds recommendations
src/recommend.py       rule-based recommendation engine
data/                  synthetic_students.csv (SYNTHETIC) + DATA_CARD.md
models/                student_model.joblib, metrics.json
tests/                 unit tests for the rule engine
```

## Setup (Python 3.12)
Windows (PowerShell):
```
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
macOS / Linux:
```
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the app
The trained model is included, so you can launch directly:
```
python app.py
```
Then open http://127.0.0.1:7860.

## Regenerate data and retrain (optional)
```
python src/generate_data.py   # rewrites data/synthetic_students.csv (seed 42)
python src/train.py           # trains on CPU, rewrites models/ files
```
The saved model was built with scikit-learn 1.9.1; load it with the same version
(pinned in `requirements.txt`). Only load `.joblib` files you trust, since they
are pickle-based.

## Tests
```
pip install pytest
pytest
```

## Model summary (synthetic data)
80/20 stratified split (480 train / 120 test), 100 trees, max depth 8.

| Metric | Value |
|---|---|
| Train accuracy | 0.979 |
| Test accuracy | 0.842 |
| 5-fold CV accuracy | 0.833 ± 0.028 |

The gap between train and test accuracy indicates moderate overfitting. Full
per-class results and the confusion matrix are in `models/metrics.json`. These
numbers say nothing about performance on real students.

## Hugging Face Spaces
The front matter above is prepared for a Gradio Space, but the project has not
been deployed.

## License
No license has been chosen yet.
