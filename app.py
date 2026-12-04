"""Gradio demo: Student Learning Recommendation (synthetic data, demo only).

UI layer only. Prediction logic lives in src/predict.py (Random Forest) and
recommendations in src/recommend.py; both are unchanged.
"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

import gradio as gr  # noqa: E402

from config import DISCLAIMER, SUBJECTS  # noqa: E402
from predict import predict  # noqa: E402

# ----------------------------------------------------------------- styling --
CSS = """
:root { --bg:#0b0b1a; --card:rgba(255,255,255,.055); --stroke:rgba(255,255,255,.12);
  --purple:#8b5cf6; --pink:#ec4899; --orange:#f59e0b; --teal:#14b8a6; --green:#10b981;
  --text:#f3f4f8; --muted:#a5a8c0; }
html, body { background: var(--bg) !important; min-height:100vh; }
body { background:
    radial-gradient(1200px 500px at 85% -10%, rgba(139,92,246,.30), transparent 60%),
    radial-gradient(900px 500px at -10% 110%, rgba(16,185,129,.22), transparent 60%),
    var(--bg) !important; background-attachment: fixed !important; }
gradio-app, .gradio-container, .gradio-container > .main, .gradio-container .app, .gradio-container .wrap.fillable {
  background: transparent !important; color: var(--text) !important; }
.gradio-container { max-width: 1480px !important; width: 100% !important; margin: auto !important; padding: 22px clamp(8px, 2vw, 20px) 12px !important;
  overflow-x: hidden; box-sizing: border-box; }
/* equal-height cards: left card stretches, button pinned to the bottom */
.card-col { align-self: stretch !important; display:flex !important; flex-direction:column !important; gap:18px !important; min-width:min(340px, 100%) !important; }
.info-wrap { margin-top:auto !important; }
.card-col > * { flex:0 0 auto !important; width:100% !important; }
#inputs { justify-content:flex-start !important; }
/* "Your Learning Journey" card */
.journey { position:relative; overflow:hidden; border-radius:18px; padding:18px 20px;
  border:1px solid rgba(139,92,246,.45);
  background:linear-gradient(135deg, rgba(139,92,246,.30), rgba(236,72,153,.15) 55%, rgba(245,158,11,.16));
  box-shadow:0 10px 30px rgba(0,0,0,.30), inset 0 1px 0 rgba(255,255,255,.10); }
.journey::before { content:""; position:absolute; right:-40px; top:-50px; width:150px; height:150px; border-radius:50%;
  background:radial-gradient(circle, rgba(236,72,153,.35), transparent 70%); pointer-events:none; }
.journey-top { display:flex; align-items:center; gap:10px; position:relative; }
.journey-icon { width:38px; height:38px; border-radius:12px; display:grid; place-items:center; flex:none;
  background:linear-gradient(135deg,#8b5cf6,#ec4899); box-shadow:0 0 16px rgba(139,92,246,.55); }
.journey-icon svg { width:24px; height:20px; }
.journey-label { font-size:.78rem; font-weight:700; letter-spacing:.14em; text-transform:uppercase; color:#c4b5fd; }
.journey-heading { position:relative; margin:12px 0 6px; font-size:1.55rem; font-weight:800; line-height:1.15; letter-spacing:-.3px;
  background:linear-gradient(90deg,#a78bfa,#f472b6 55%,#fbbf24); -webkit-background-clip:text; background-clip:text; color:transparent; }
.journey-text { position:relative; margin:0; color:#d9dbee; font-size:.95rem; line-height:1.55; }
.journey-steps { position:relative; display:flex; gap:8px; margin-top:14px; }
.journey-steps span { flex:1; height:6px; border-radius:99px; }
.journey-steps span:nth-child(1) { background:#8b5cf6; } .journey-steps span:nth-child(2) { background:#10b981; }
.journey-steps span:nth-child(3) { background:#f59e0b; }
@media (max-width: 640px) { .journey { padding:16px; } .journey-heading { font-size:1.3rem; } }
#fields { background:transparent !important; border:none !important; box-shadow:none !important; padding:0 !important; gap:22px !important; }
#predict-btn { margin-top:12px !important; }
#inputs { --block-label-text-size:1.05rem; --block-title-text-size:1.05rem; --input-text-size:1rem; }
#inputs input[type=number] { width:76px !important; font-size:1rem !important; text-align:center; }
#inputs input[type=range] + * , #inputs .range_input { font-size:.9rem; }
#predict-btn:focus, #predict-btn:focus-visible { outline:none !important; }
#predict-btn:focus-visible { box-shadow:0 0 0 3px rgba(167,139,250,.55), 0 8px 28px rgba(139,92,246,.45) !important; }
.gradio-container .main, .gradio-container .app, .gradio-container .contain { max-width: 1480px !important; width: 100% !important; }
#att { --slider-color:#8b5cf6; } #quiz { --slider-color:#ec4899; } #asg { --slider-color:#10b981; }
footer { display: none !important; }

/* header */
.sl-header { display:flex; align-items:center; justify-content:space-between; padding:14px 8px 18px; }
.sl-brand { display:flex; align-items:center; gap:18px; }
.sl-logo { width:78px; height:60px; }
.sl-divider { width:1px; height:58px; background:var(--stroke); }
.sl-title { font-size:2.5rem; font-weight:800; line-height:1.05; margin:0; color:#fff; letter-spacing:-.5px; }
.sl-title span { background:linear-gradient(90deg,#7c8cff,#a78bfa,#ec4899); -webkit-background-clip:text;
  background-clip:text; color:transparent; }
.sl-tag { color:var(--muted); font-size:1.1rem; margin-top:6px; }
.sl-deco { font-size:3rem; filter:drop-shadow(0 0 18px rgba(245,158,11,.55)); letter-spacing:6px; }

/* glass cards */
.glass { background:var(--card) !important; border:1px solid var(--stroke) !important; border-radius:22px !important;
  backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); padding:20px !important;
  box-shadow:0 12px 40px rgba(0,0,0,.35), inset 0 1px 0 rgba(255,255,255,.08); }
.glass.left { border-color:rgba(139,92,246,.45) !important; }
.card-title { display:flex; align-items:center; gap:12px; font-size:1.35rem; font-weight:700; margin-bottom:6px; }
.icon-chip { width:44px; height:44px; border-radius:50%; display:grid; place-items:center; font-size:1.3rem;
  background:linear-gradient(135deg,#8b5cf6,#6d28d9); box-shadow:0 0 18px rgba(139,92,246,.5); }
.icon-chip.green { background:linear-gradient(135deg,#10b981,#059669); box-shadow:0 0 18px rgba(16,185,129,.5); }
.badge { margin-left:auto; font-size:.9rem; font-weight:600; color:#6ee7b7; padding:7px 14px; border-radius:999px;
  background:rgba(16,185,129,.16); border:1px solid rgba(16,185,129,.4); }

/* inputs */
#inputs .block, #inputs .form, #inputs fieldset { background:transparent !important; border:none !important; box-shadow:none !important; }
#inputs label span, #inputs .block-title, #inputs label > span { color:#fff !important; font-weight:600 !important; font-size:1rem !important; }
#inputs input[type=number], #inputs input[type=text], #inputs .wrap-inner, #inputs select {
  background:rgba(8,8,20,.7) !important; color:#fff !important; border:1px solid var(--stroke) !important; border-radius:12px !important; }
#inputs input[type=range] { height:8px; border-radius:99px; }
#att input[type=range] { accent-color:#8b5cf6; }
#quiz input[type=range] { accent-color:#ec4899; }
#asg input[type=range] { accent-color:#10b981; }
#inputs ul.options, #inputs .options { background:#14142b !important; border:1px solid var(--stroke) !important; }
#inputs li.item { color:#fff !important; }
#inputs li.item:hover, #inputs li.selected { background:rgba(139,92,246,.35) !important; }
#predict-btn { background:linear-gradient(90deg,#3b82f6,#8b5cf6 50%,#fb923c) !important; color:#fff !important;
  border:none !important; border-radius:16px !important; font-size:1.25rem !important; font-weight:700 !important;
  padding:16px !important; box-shadow:0 8px 28px rgba(139,92,246,.45); transition:transform .15s, box-shadow .15s; }
#predict-btn:hover { transform:translateY(-2px); box-shadow:0 12px 34px rgba(236,72,153,.5); }

/* results */
.hero { display:flex; align-items:center; gap:24px; border-radius:20px; padding:22px 28px; margin:10px 0 16px;
  border:1px solid rgba(255,255,255,.18); }
.hero.good { background:linear-gradient(120deg,rgba(16,185,129,.55),rgba(20,184,166,.40)); }
.hero.average { background:linear-gradient(120deg,rgba(16,185,129,.50),rgba(20,184,166,.45)); }
.hero.needs { background:linear-gradient(120deg,rgba(245,158,11,.50),rgba(236,72,153,.40)); }
.hero .trophy { font-size:4.2rem; padding-right:24px; border-right:1px solid rgba(255,255,255,.25); }
.hero .label { color:#d1fae5; font-size:1.2rem; font-weight:600; }
.hero .value { font-size:3.2rem; font-weight:800; line-height:1.1; color:#fff; }
.hero.needs .value { font-size:2.5rem; }
.score-box { border:1px solid var(--stroke); border-radius:18px; padding:16px 20px; background:rgba(0,0,0,.22); margin-bottom:16px; }
.score-title { font-weight:700; margin-bottom:10px; }
.score-body { display:flex; align-items:center; gap:28px; }
.donut { width:112px; height:112px; border-radius:50%; display:grid; place-items:center; flex:none; }
.donut > div { width:80px; height:80px; border-radius:50%; background:#12122a; display:grid; place-items:center;
  font-size:1.5rem; font-weight:800; }
.score-rows { flex:1; border-left:1px solid var(--stroke); padding-left:24px; }
.score-row { display:flex; align-items:center; gap:12px; padding:7px 0; border-bottom:1px solid rgba(255,255,255,.07); }
.score-row:last-child { border-bottom:none; }
.dot { width:16px; height:16px; border-radius:50%; flex:none; }
.score-row .pct { margin-left:auto; font-weight:700; }
.rec-title { display:flex; align-items:center; gap:10px; font-weight:700; margin:6px 0 12px; font-size:1.05rem; }
.res { container-type:inline-size; width:100%; }
/* 6-column grid: every row is full width (3 per row; a lone leftover spans 6, two leftovers span 3 each) */
.rec-grid { display:grid; grid-template-columns:repeat(6, minmax(0, 1fr)); gap:14px; }
.rec { display:flex; flex-direction:column; align-items:center; box-sizing:border-box; min-width:0;
  border-radius:16px; padding:18px 16px; text-align:center; border:1px solid var(--stroke); overflow-wrap:anywhere; }
.rec.s2 { grid-column:span 2; } .rec.s3 { grid-column:span 3; } .rec.s6 { grid-column:span 6; }
/* Responsive (plain media queries: Gradio rewrites custom CSS and does not handle @container reliably) */
@media (max-width: 1180px) {
  .rec.s2, .rec.s3 { grid-column:span 3; } .rec.odd-last { grid-column:span 6; }
}
@media (max-width: 900px) {
  .hero { padding:16px 18px; gap:16px; } .hero .trophy { font-size:3rem; padding-right:16px; }
  .hero .value { font-size:2.3rem; } .hero.needs .value { font-size:1.9rem; }
  .score-body { flex-direction:column; align-items:stretch; gap:16px; }
  .donut { align-self:center; }
  .score-rows { border-left:none; padding-left:0; border-top:1px solid var(--stroke); padding-top:8px; }
}
@media (max-width: 420px) {
  .rec.s2, .rec.s3, .rec.odd-last { grid-column:span 6; }
  .hero { flex-direction:column; text-align:center; } .hero .trophy { border-right:none; padding-right:0; }
}
.rec .ic { font-size:1.9rem; line-height:1; }
.rec .h { font-weight:700; font-size:1rem; margin:10px 0 6px; line-height:1.25; }
.rec .t { color:#dfe1f2; font-size:.9rem; line-height:1.45; }
.rec.c0 { background:linear-gradient(160deg,rgba(99,102,241,.45),rgba(139,92,246,.18)); border-color:rgba(139,92,246,.5); }
.rec.c1 { background:linear-gradient(160deg,rgba(16,185,129,.40),rgba(20,184,166,.15)); border-color:rgba(16,185,129,.5); }
.rec.c2 { background:linear-gradient(160deg,rgba(245,158,11,.40),rgba(236,72,153,.18)); border-color:rgba(245,158,11,.5); }
.sl-note { text-align:center; color:var(--muted); font-size:.9rem; padding:16px 0 4px; }
.sl-header { flex-wrap:wrap; gap:12px; }
@media (max-width: 800px) {
  .sl-title { font-size:1.9rem; } .sl-deco { display:none; } .sl-logo { width:56px; height:44px; } .sl-divider { height:44px; }
  .sl-tag { font-size:.95rem; } .glass { padding:16px !important; border-radius:18px !important; }
  .card-title { font-size:1.15rem; } .badge { font-size:.8rem; padding:5px 10px; }
}
@media (max-width: 640px) {
  div.main.fillable, .main.app, main.contain { padding-left:0 !important; padding-right:0 !important; }
  .html-container { padding:0 !important; }
  .glass { padding:14px !important; }
  #inputs input[type=number] { width:58px !important; font-size:.95rem !important; }
  #inputs { --block-label-text-size:.95rem; --block-title-text-size:.95rem; }
  .card-title { flex-wrap:wrap; } .badge { white-space:nowrap; }
  .rec { padding:14px 12px; }
}
@media (max-width: 420px) {
  .sl-title { font-size:1.4rem; } .sl-brand { gap:10px; min-width:0; } .sl-divider { display:none; }
  .sl-logo { width:46px; height:36px; } .sl-tag { font-size:.85rem; } .sl-header { padding:6px 4px 12px; }
}
"""

CAP_SVG = (
    '<svg viewBox="0 0 80 60" fill="none" aria-hidden="true">'
    '<path d="M40 4 6 20l34 16 34-16L40 4Z" fill="#fff"/>'
    '<path d="M20 29v11c0 5 9 9 20 9s20-4 20-9V29L40 40 20 29Z" fill="rgba(255,255,255,.75)"/>'
    '<path d="M74 21v14" stroke="#fff" stroke-width="4" stroke-linecap="round"/></svg>'
)

JOURNEY = (
    f'<div class="journey"><div class="journey-top"><div class="journey-icon">{CAP_SVG}</div>'
    '<div class="journey-label">Your Learning Journey</div></div>'
    '<div class="journey-heading">Learn. Improve. Succeed.</div>'
    '<p class="journey-text">Every small step brings you closer to your learning goals. '
    'Keep practicing and make progress every day!</p>'
    '<div class="journey-steps"><span></span><span></span><span></span></div></div>'
)

LOGO_SVG = (
    '<svg class="sl-logo" viewBox="0 0 80 60" fill="none">'
    '<path d="M40 4 6 20l34 16 34-16L40 4Z" fill="#4f6df5"/>'
    '<path d="M20 29v11c0 5 9 9 20 9s20-4 20-9V29L40 40 20 29Z" fill="#7c5cf0"/>'
    '<path d="M74 21v14" stroke="#38bdf8" stroke-width="3" stroke-linecap="round"/>'
    '<path d="M2 50c12-4 26-3 38 4 12-7 26-8 38-4" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>'
)

HEADER = (
    f'<div class="sl-header"><div class="sl-brand">{LOGO_SVG}<div class="sl-divider"></div>'
    '<div><h1 class="sl-title">StudentLearning<span>AI</span></h1>'
    '<div class="sl-tag">Smarter Learning. Better Future.</div></div></div>'
    '<div class="sl-deco">🌱💡📚</div></div>'
)

FOOTER = f'<div class="sl-note">ⓘ Note: {html.escape(DISCLAIMER)}</div>'

CLASS_STYLE = {  # category -> (css class, trophy)
    "Good": ("good", "🏆"),
    "Average": ("average", "🏆"),
    "Needs Improvement": ("needs", "📈"),
}
DOT_COLOR = {"Average": "#10b981", "Good": "#ec4899", "Needs Improvement": "#f59e0b"}
DONUT_COLOR = {"Good": "#ec4899", "Average": "#10b981", "Needs Improvement": "#f59e0b"}


def _span_class(idx: int, n: int) -> str:
    """Grid span so each row of the 3-column layout is completely filled."""
    remaining = n - (idx // 3) * 3
    return "s2" if remaining >= 3 else ("s3" if remaining == 2 else "s6")


def _rec_card(text: str, idx: int, n: int = 3):
    """Derive a card icon/heading from a recommendation sentence (display only)."""
    t = text.lower()
    if t.startswith("attendance is low"):
        icon, head = "📅", "Low Attendance"
    elif t.startswith("quiz scores are low"):
        icon, head = "✅", "Low Quiz Scores"
    elif t.startswith("assignment scores are low"):
        icon, head = "📝", "Low Assignment Scores"
    elif t.startswith("quizzes are fine"):
        icon, head = "📝", "Assignments Lag"
    elif t.startswith("assignments are fine"):
        icon, head = "✅", "Quizzes Lag"
    elif "tip:" in t:
        subj, _, text = text.partition(" tip: ")
        icon, head = "📖", f"{subj} Tip"
    elif "mentor" in t:
        icon, head = "🤝", "Get Support"
    elif t.startswith("great work"):
        icon, head = "🌟", "Keep It Up"
    elif t.startswith("steady"):
        icon, head = "📈", "Track Progress"
    elif t.startswith("keep all three"):
        icon, head = "🎯", "Stay Consistent"
    else:
        icon, head = "💡", "Study Smart"
    if head in ("Low Attendance", "Low Quiz Scores", "Low Assignment Scores", "Assignments Lag", "Quizzes Lag") \
            and ": " in text:
        text = text.split(": ", 1)[1]          # heading already says the problem; keep the advice
        text = text[0].upper() + text[1:]
    odd_last = " odd-last" if (n % 2 == 1 and idx == n - 1) else ""
    return (f'<div class="rec c{idx % 3} {_span_class(idx, n)}{odd_last}"><div class="ic">{icon}</div>'
            f'<div class="h">{html.escape(head)}</div><div class="t">{html.escape(text)}</div></div>')


def render_results(category, probs, recs) -> str:
    cls, trophy = CLASS_STYLE.get(category, ("average", "🏆"))
    ordered = sorted(probs.items(), key=lambda kv: kv[1], reverse=True)
    top_label, top_p = ordered[0]
    pct = round(top_p * 100)
    # donut ring: segments for each class in descending order
    stops, acc = [], 0.0
    for label, p in ordered:
        stops.append(f"{DONUT_COLOR[label]} {acc:.1f}% {acc + p * 100:.1f}%")
        acc += p * 100
    rows = "".join(
        f'<div class="score-row"><span class="dot" style="background:{DOT_COLOR[l]}"></span>'
        f'<span>{html.escape(l)}</span><span class="pct">{round(p * 100)}%</span></div>'
        for l, p in ordered)
    cards = "".join(_rec_card(r, i, len(recs)) for i, r in enumerate(recs))
    return (
        f'<div class="res"><div class="hero {cls}"><div class="trophy">{trophy}</div><div>'
        f'<div class="label">Predicted Performance Category</div>'
        f'<div class="value">{html.escape(category)}</div></div></div>'
        f'<div class="score-box"><div class="score-title">🎯 Model Score (Demo Only)</div>'
        f'<div class="score-body"><div class="donut" style="background:conic-gradient({", ".join(stops)})">'
        f'<div>{pct}%</div></div><div class="score-rows">{rows}</div></div></div>'
        f'<div class="rec-title">💡 Personalized Learning Recommendations</div>'
        f'<div class="rec-grid">{cards}</div></div>'
    )


def run(attendance, quiz_score, assignment_score, subject):
    try:
        category, probs, recs = predict(attendance, quiz_score, assignment_score, subject)
    except FileNotFoundError as e:
        raise gr.Error(str(e))
    return render_results(category, probs, recs)


def _initial_results() -> str:
    """Pre-render the result for the default slider values (no flash on page load)."""
    try:
        return run(80, 65, 65, SUBJECTS[0])
    except Exception:  # e.g. model file missing; the Predict button will surface the error
        return '<div class="sl-note">Press <b>Predict</b> to see results.</div>'


# ------------------------------------------------------------------- layout --
with gr.Blocks(title="StudentLearningAI (Demo)") as demo:
    gr.HTML(HEADER)
    with gr.Row(equal_height=True):
        with gr.Column(scale=5, elem_classes=["glass", "left", "card-col"], elem_id="inputs"):
            gr.HTML('<div class="card-title"><div class="icon-chip">👤</div>Student Inputs</div>')
            with gr.Column(elem_classes="field-group", elem_id="fields"):
                attendance = gr.Slider(0, 100, value=80, step=1, label="📅 Attendance (%)", elem_id="att")
                quiz = gr.Slider(0, 100, value=65, step=1, label="✅ Quiz score", elem_id="quiz")
                assignment = gr.Slider(0, 100, value=65, step=1, label="📝 Assignment score", elem_id="asg")
                subject = gr.Dropdown(SUBJECTS, value=SUBJECTS[0], label="📖 Subject", elem_id="subject")
            btn = gr.Button("✨ Predict", elem_id="predict-btn")
            gr.HTML(JOURNEY, elem_classes="info-wrap")
        with gr.Column(scale=6, elem_classes=["glass", "card-col"]):
            gr.HTML('<div class="card-title"><div class="icon-chip green">📊</div>Prediction Results'
                    '<span class="badge">✔ Model Ready</span></div>')
            results = gr.HTML(_initial_results())
    gr.HTML(FOOTER)

    inputs = [attendance, quiz, assignment, subject]
    btn.click(run, inputs, results)

if __name__ == "__main__":
    demo.launch(css=CSS, theme=gr.themes.Base(primary_hue="purple", neutral_hue="slate"))
