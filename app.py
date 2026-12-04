"""Gradio demo: Student Learning Recommendation (synthetic data, demo only)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

import gradio as gr  # noqa: E402

from config import DISCLAIMER, SUBJECTS  # noqa: E402
from predict import predict  # noqa: E402


def run(attendance, quiz_score, assignment_score, subject):
    try:
        category, probs, recs = predict(attendance, quiz_score, assignment_score, subject)
    except FileNotFoundError as e:
        raise gr.Error(str(e))
    rec_md = "\n".join(f"- {r}" for r in recs)
    return category, probs, rec_md


with gr.Blocks(title="Student Learning Recommendation (Demo)") as demo:
    gr.Markdown("# Student Learning Recommendation\n"
                f"**{DISCLAIMER}**")
    with gr.Row():
        with gr.Column():
            attendance = gr.Slider(0, 100, value=80, step=1, label="Attendance (%)")
            quiz = gr.Slider(0, 100, value=65, step=1, label="Quiz score")
            assignment = gr.Slider(0, 100, value=65, step=1, label="Assignment score")
            subject = gr.Dropdown(SUBJECTS, value=SUBJECTS[0], label="Subject")
            btn = gr.Button("Predict", variant="primary")
        with gr.Column():
            category = gr.Textbox(label="Predicted performance category")
            probs = gr.Label(label="Model score (demo only)")
            recs = gr.Markdown(label="Recommendations")
    btn.click(run, [attendance, quiz, assignment, subject], [category, probs, recs])

if __name__ == "__main__":
    demo.launch()
