"""
AI Interview Assistant — Premium SaaS Edition
==============================================
A professional, modern Streamlit web app for AI-powered mock interviews.
Supports 15 roles, 35+ skills, multiple difficulty levels and interview modes.

Version: 2.0.0
"""

# ──────────────────────────────────────────────────────────────
# Imports
# ──────────────────────────────────────────────────────────────
import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai

# ──────────────────────────────────────────────────────────────
# Bootstrap
# ──────────────────────────────────────────────────────────────
load_dotenv()

st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────────────────
# Constants
# ──────────────────────────────────────────────────────────────
ROLES = [
    "Python Developer",
    "Machine Learning Engineer",
    "Data Analyst",
    "Data Scientist",
    "AI Engineer",
    "Backend Developer",
    "Software Engineer",
    "Frontend Developer",
    "Full Stack Developer",
    "DevOps Engineer",
    "Cloud Engineer",
    "Database Engineer",
    "Cybersecurity Analyst",
    "Business Analyst",
    "Product Analyst",
]

SKILLS = [
    "Python", "Java", "C++", "SQL", "NumPy", "Pandas", "Scikit-learn",
    "Matplotlib", "Seaborn", "TensorFlow", "PyTorch", "Flask", "Django",
    "FastAPI", "Machine Learning", "Deep Learning", "NLP", "Computer Vision",
    "Data Structures", "Algorithms", "Statistics", "Probability", "Power BI",
    "Tableau", "Excel", "Git", "Docker", "Kubernetes", "AWS", "Azure", "GCP",
    "Linux", "REST APIs", "MongoDB", "MySQL", "PostgreSQL",
]

DIFFICULTIES = ["Easy", "Medium", "Hard", "Expert"]

MODES = ["Technical", "Behavioral", "System Design", "HR", "Mixed"]

DIFFICULTY_COLORS = {
    "Easy":   ("#00D4AA", "rgba(0,212,170,0.15)"),
    "Medium": ("#FFB347", "rgba(255,179,71,0.15)"),
    "Hard":   ("#FF6B6B", "rgba(255,107,107,0.15)"),
    "Expert": ("#C678DD", "rgba(198,120,221,0.15)"),
}

MODE_ICONS = {
    "Technical":     "⚙️",
    "Behavioral":    "🧠",
    "System Design": "🏗️",
    "HR":            "🤝",
    "Mixed":         "🎲",
}


# ──────────────────────────────────────────────────────────────
# CSS
# ──────────────────────────────────────────────────────────────
def apply_styles():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Fira+Code:wght@400;500&display=swap');

    /* ── Base ── */
    :root {
        --bg:        #070B14;
        --bg2:       #0D1117;
        --surface:   #161B27;
        --surface2:  #1C2333;
        --border:    rgba(99,102,241,0.2);
        --border2:   rgba(255,255,255,0.06);
        --primary:   #6366F1;
        --primary2:  #818CF8;
        --teal:      #14B8A6;
        --amber:     #F59E0B;
        --rose:      #F43F5E;
        --purple:    #A855F7;
        --text1:     #F1F5F9;
        --text2:     #94A3B8;
        --text3:     #475569;
        --radius:    14px;
        --radius-sm: 8px;
    }

    html, body, [data-testid="stAppViewContainer"] {
        background: var(--bg) !important;
        font-family: 'Inter', sans-serif !important;
        color: var(--text1) !important;
    }

    .stApp { background: var(--bg) !important; }
    #MainMenu, footer, header { visibility: hidden; }

    .main .block-container {
        padding: 0 2.5rem 4rem !important;
        max-width: 1200px !important;
    }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: var(--bg2) !important;
        border-right: 1px solid var(--border2) !important;
    }
    [data-testid="stSidebar"] .block-container { padding: 1.5rem 1.2rem !important; }
    [data-testid="stSidebar"] * { color: var(--text2) !important; }
    [data-testid="stSidebar"] h2 { color: var(--text1) !important; font-size: 0.85rem !important; letter-spacing: 0.1em !important; text-transform: uppercase !important; }
    [data-testid="stSidebar"] strong { color: var(--text1) !important; }
    [data-testid="stSidebar"] hr { border-color: var(--border2) !important; margin: 1rem 0 !important; }

    /* ── Inputs ── */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div,
    .stMultiSelect > div > div {
        background: var(--surface) !important;
        border: 1px solid var(--border) !important;
        border-radius: var(--radius-sm) !important;
        color: var(--text1) !important;
        font-family: 'Inter', sans-serif !important;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--primary) !important;
        box-shadow: 0 0 0 3px rgba(99,102,241,0.12) !important;
    }
    /* Multiselect tags */
    .stMultiSelect span[data-baseweb="tag"] {
        background: rgba(99,102,241,0.2) !important;
        border: 1px solid rgba(99,102,241,0.4) !important;
        border-radius: 6px !important;
        color: #A5B4FC !important;
    }
    label, .stTextInput label, .stTextArea label,
    .stSelectbox label, .stMultiSelect label,
    .stSlider label, .stRadio label {
        color: var(--text2) !important;
        font-weight: 500 !important;
        font-size: 0.82rem !important;
        letter-spacing: 0.04em !important;
        text-transform: uppercase !important;
    }
    /* Radio buttons */
    .stRadio > div { flex-direction: row !important; gap: 0.5rem !important; flex-wrap: wrap !important; }
    .stRadio > div > label {
        background: var(--surface) !important;
        border: 1px solid var(--border) !important;
        border-radius: var(--radius-sm) !important;
        padding: 0.4rem 1rem !important;
        cursor: pointer !important;
        transition: all 0.2s ease !important;
        text-transform: none !important;
        font-size: 0.9rem !important;
        font-weight: 500 !important;
        color: var(--text2) !important;
        letter-spacing: normal !important;
    }
    .stRadio > div > label:has(input:checked) {
        background: rgba(99,102,241,0.2) !important;
        border-color: var(--primary) !important;
        color: #A5B4FC !important;
    }
    /* Slider */
    .stSlider > div > div > div > div { background: var(--primary) !important; }
    [data-testid="stSlider"] { color: var(--text1) !important; }

    /* ── Buttons ── */
    .stButton > button {
        background: linear-gradient(135deg, #6366F1, #8B5CF6) !important;
        color: white !important;
        border: none !important;
        border-radius: var(--radius-sm) !important;
        padding: 0.65rem 1.5rem !important;
        font-weight: 600 !important;
        font-size: 0.92rem !important;
        font-family: 'Inter', sans-serif !important;
        letter-spacing: 0.02em !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 4px 20px rgba(99,102,241,0.3) !important;
        width: 100% !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 30px rgba(99,102,241,0.5) !important;
    }
    .stButton > button:active { transform: translateY(0px) !important; }

    /* ── Alerts ── */
    .stSuccess > div, .stError > div, .stWarning > div, .stInfo > div {
        border-radius: var(--radius-sm) !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.9rem !important;
    }

    /* Spinner */
    [data-testid="stSpinner"] { color: var(--primary) !important; }

    /* Scrollbar */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: var(--bg2); }
    ::-webkit-scrollbar-thumb { background: var(--surface2); border-radius: 3px; }
    </style>
    """, unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────
# Gemini Helpers
# ──────────────────────────────────────────────────────────────
def get_model():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        st.error("⚠️ **GEMINI_API_KEY not found.** Add it to your `.env` file and restart.")
        return None
    try:
        genai.configure(api_key=api_key)
        return genai.GenerativeModel("gemini-2.0-flash")
    except Exception as e:
        st.error(f"⚠️ **API configuration error:** {e}")
        return None


def generate_questions(model, role, skills, difficulty, mode, count):
    skills_str = ", ".join(skills) if skills else "general"
    prompt = f"""
You are a senior {role} hiring manager at a FAANG-level technology company.

Generate exactly {count} interview questions for a candidate applying for: **{role}**
Skills: {skills_str}
Difficulty level: {difficulty}
Interview mode: {mode}

Guidelines per mode:
- Technical: focus on coding, architecture, tools, debugging, problem-solving
- Behavioral: focus on STAR-method situational questions, teamwork, leadership
- System Design: focus on scalability, architecture, trade-offs, design decisions
- HR: focus on motivation, culture fit, career goals, salary, conflict resolution
- Mixed: blend of all the above types

Guidelines per difficulty:
- Easy: fundamental/beginner concepts
- Medium: intermediate with some depth
- Hard: advanced, edge cases, optimisation
- Expert: deep mastery, system-level, real-world trade-offs

Rules:
- Number each question 1 to {count}
- Each question on its own line, formatted as: "1. Question here"
- Keep each question concise (1–2 sentences max)
- Do NOT include commentary, headings, or explanations
"""
    try:
        response = model.generate_content(prompt)
        lines = [l.strip() for l in response.text.strip().split("\n") if l.strip()]
        questions = []
        for line in lines:
            for sep in [". ", ") ", "- "]:
                prefix = line.split(sep, 1)
                if len(prefix) == 2 and prefix[0].strip().isdigit():
                    questions.append(prefix[1].strip())
                    break
            else:
                if line and not line[0].isdigit():
                    questions.append(line)
            if len(questions) == count:
                break
        return questions[:count]
    except Exception as e:
        st.error(f"⚠️ **Question generation failed:** {e}")
        return []


def evaluate_answers(model, role, skills, difficulty, mode, qa_pairs):
    skills_str = ", ".join(skills) if skills else "general"
    qa_block = "\n".join(
        f"Q{i}: {p['question']}\nA{i}: {p['answer']}"
        for i, p in enumerate(qa_pairs, 1)
    )
    prompt = f"""
You are an expert technical interviewer evaluating a candidate for: **{role}**
Skills declared: {skills_str}
Difficulty: {difficulty} | Mode: {mode}

Questions & Answers:
{qa_block}

Evaluate rigorously. Return your evaluation in EXACTLY this structure:

SCORE: <integer 0-10>

STRENGTHS:
• <point 1>
• <point 2>
• <point 3>

WEAKNESSES:
• <point 1>
• <point 2>
• <point 3>

SUGGESTIONS:
• <point 1>
• <point 2>
• <point 3>

QUESTION_SCORES:
Q1: <score 0-10>
Q2: <score 0-10>
...

Rules:
- Be specific. Reference actual answers.
- Adjust scoring relative to the {difficulty} difficulty.
- Use only bullet points (•) for list items.
"""
    try:
        response = model.generate_content(prompt)
        return parse_evaluation(response.text, len(qa_pairs))
    except Exception as e:
        st.error(f"⚠️ **Evaluation failed:** {e}")
        return None


def parse_evaluation(raw: str, num_questions: int) -> dict:
    result = {
        "score": "N/A",
        "strengths": "",
        "weaknesses": "",
        "suggestions": "",
        "question_scores": [],
    }
    section_map = {
        "SCORE": "score",
        "STRENGTHS": "strengths",
        "WEAKNESSES": "weaknesses",
        "SUGGESTIONS": "suggestions",
        "QUESTION_SCORES": "question_scores",
    }
    current = None
    buffer = []

    for line in raw.strip().split("\n"):
        s = line.strip()
        matched = False
        for header, key in section_map.items():
            if s.upper().startswith(header + ":"):
                if current and current not in ("score", "question_scores"):
                    result[current] = "\n".join(buffer).strip()
                current = key
                buffer = []
                inline = s[len(header) + 1:].strip()
                if key == "score" and inline:
                    result["score"] = inline
                elif inline:
                    buffer.append(inline)
                matched = True
                break
        if not matched and current and current not in ("score", "question_scores"):
            buffer.append(line)
        elif not matched and current == "question_scores" and s:
            # Parse "Q1: 7" style lines
            try:
                score_val = int(s.split(":")[-1].strip())
                result["question_scores"].append(min(10, max(0, score_val)))
            except ValueError:
                pass

    if current and current not in ("score", "question_scores"):
        result[current] = "\n".join(buffer).strip()

    # Pad question scores if missing
    while len(result["question_scores"]) < num_questions:
        result["question_scores"].append(0)

    return result


# ──────────────────────────────────────────────────────────────
# UI Components
# ──────────────────────────────────────────────────────────────
def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style="text-align:center;margin-bottom:1.5rem;">
            <div style="font-size:2.2rem;margin-bottom:0.3rem;">🎯</div>
            <div style="font-weight:800;font-size:1.05rem;color:#F1F5F9;">AI Interview Assistant</div>
            <div style="font-size:0.75rem;color:#475569;margin-top:0.2rem;">Premium Edition v2.0</div>
        </div>
        """, unsafe_allow_html=True)
        st.divider()

        st.markdown("## 📖 How to Use")
        steps = [
            ("1", "Fill in your profile", "Name, role, and skills"),
            ("2", "Configure session", "Difficulty, mode & question count"),
            ("3", "Generate questions", "Click the Generate button"),
            ("4", "Answer all questions", "Type in each answer field"),
            ("5", "Get AI feedback", "Click Evaluate Answers"),
        ]
        for num, title, desc in steps:
            st.markdown(f"""
            <div style="display:flex;gap:0.7rem;align-items:flex-start;margin-bottom:0.8rem;">
                <div style="min-width:22px;height:22px;background:linear-gradient(135deg,#6366F1,#8B5CF6);
                    border-radius:50%;display:flex;align-items:center;justify-content:center;
                    font-size:0.7rem;font-weight:700;color:white;margin-top:1px;">{num}</div>
                <div>
                    <div style="font-weight:600;font-size:0.87rem;color:#F1F5F9;">{title}</div>
                    <div style="font-size:0.78rem;color:#475569;">{desc}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.divider()
        st.markdown("## 🏆 Difficulty Guide")
        for level, (color, _) in DIFFICULTY_COLORS.items():
            labels = {
                "Easy": "Foundational concepts",
                "Medium": "Intermediate depth",
                "Hard": "Advanced & edge cases",
                "Expert": "Mastery-level questions",
            }
            st.markdown(f"""
            <div style="display:flex;align-items:center;gap:0.5rem;margin-bottom:0.5rem;">
                <div style="width:8px;height:8px;border-radius:50%;background:{color};"></div>
                <span style="font-weight:600;font-size:0.82rem;color:{color};">{level}</span>
                <span style="font-size:0.78rem;color:#475569;">— {labels[level]}</span>
            </div>
            """, unsafe_allow_html=True)

        st.divider()
        st.markdown("""
        <div style="text-align:center;font-size:0.75rem;color:#334155;padding-top:0.5rem;">
            Powered by <span style="color:#6366F1;font-weight:600;">Google Gemini 2.0</span>
        </div>
        """, unsafe_allow_html=True)


def render_hero():
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(99,102,241,0.12) 0%, rgba(139,92,246,0.08) 50%, rgba(20,184,166,0.06) 100%);
        border: 1px solid rgba(99,102,241,0.2);
        border-radius: 20px;
        padding: 3rem 2.5rem 2.5rem;
        text-align: center;
        margin: 1.5rem 0 2rem;
        position: relative;
        overflow: hidden;
    ">
        <div style="
            position:absolute;top:-60px;right:-60px;width:220px;height:220px;
            background:radial-gradient(circle, rgba(99,102,241,0.15), transparent 70%);
            border-radius:50%;pointer-events:none;
        "></div>
        <div style="
            position:absolute;bottom:-60px;left:-60px;width:200px;height:200px;
            background:radial-gradient(circle, rgba(20,184,166,0.1), transparent 70%);
            border-radius:50%;pointer-events:none;
        "></div>
        <div style="position:relative;">
            <div style="
                display:inline-block;
                background:rgba(99,102,241,0.15);
                border:1px solid rgba(99,102,241,0.3);
                border-radius:20px;
                padding:0.3rem 1rem;
                font-size:0.75rem;
                font-weight:600;
                color:#A5B4FC;
                letter-spacing:0.1em;
                text-transform:uppercase;
                margin-bottom:1.2rem;
            ">✦ AI-Powered Interview Preparation</div>
            <h1 style="
                font-size:3rem;
                font-weight:900;
                margin:0 0 0.8rem;
                background:linear-gradient(135deg,#6366F1 0%,#A78BFA 50%,#14B8A6 100%);
                -webkit-background-clip:text;
                -webkit-text-fill-color:transparent;
                background-clip:text;
                line-height:1.1;
            ">AI Interview Assistant</h1>
            <p style="
                font-size:1.1rem;
                color:#64748B;
                margin:0;
                max-width:600px;
                margin:0 auto;
                line-height:1.6;
            ">Generate personalised technical questions · Practice your answers<br>
            Receive instant AI-powered evaluation & feedback</p>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_metric_cards():
    cols = st.columns(4)
    metrics = [
        ("15", "Supported Roles", "#6366F1", "💼", "From Python Dev to DevOps"),
        ("36+", "Skills Available", "#14B8A6", "🛠️", "Searchable multiselect"),
        ("5 Modes", "Interview Types", "#A855F7", "🎯", "Technical to Behavioral"),
        ("Instant", "AI Evaluation", "#F59E0B", "⚡", "Gemini 2.0 powered"),
    ]
    for col, (value, label, color, icon, sub) in zip(cols, metrics):
        with col:
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, {color}15, {color}05);
                border: 1px solid {color}30;
                border-radius: 14px;
                padding: 1.3rem 1.2rem;
                text-align: center;
                transition: all 0.3s ease;
                cursor: default;
            ">
                <div style="font-size:1.6rem;margin-bottom:0.3rem;">{icon}</div>
                <div style="
                    font-size:1.7rem;
                    font-weight:800;
                    color:{color};
                    line-height:1.1;
                    margin-bottom:0.2rem;
                ">{value}</div>
                <div style="font-size:0.85rem;font-weight:600;color:#CBD5E1;margin-bottom:0.2rem;">{label}</div>
                <div style="font-size:0.72rem;color:#475569;">{sub}</div>
            </div>
            """, unsafe_allow_html=True)


def render_section_header(icon, title, subtitle=""):
    st.markdown(f"""
    <div style="display:flex;align-items:center;gap:0.8rem;margin:1.5rem 0 1rem;">
        <div style="
            width:36px;height:36px;
            background:rgba(99,102,241,0.15);
            border:1px solid rgba(99,102,241,0.3);
            border-radius:8px;
            display:flex;align-items:center;justify-content:center;
            font-size:1rem;
        ">{icon}</div>
        <div>
            <div style="font-weight:700;font-size:1.05rem;color:#F1F5F9;">{title}</div>
            {"<div style='font-size:0.8rem;color:#475569;'>" + subtitle + "</div>" if subtitle else ""}
        </div>
    </div>
    """, unsafe_allow_html=True)


def card_wrap(content_fn, *args, **kwargs):
    """Wraps content in a styled card div using a Streamlit container."""
    st.markdown("""
    <div style="
        background:#0D1117;
        border:1px solid rgba(255,255,255,0.06);
        border-radius:14px;
        padding:1.6rem;
        margin-bottom:1.2rem;
    ">
    """, unsafe_allow_html=True)
    content_fn(*args, **kwargs)
    st.markdown("</div>", unsafe_allow_html=True)


def render_question_card(index, question, difficulty):
    color, bg = DIFFICULTY_COLORS.get(difficulty, ("#6366F1", "rgba(99,102,241,0.1)"))
    st.markdown(f"""
    <div style="
        background:{bg};
        border:1px solid {color}40;
        border-left:3px solid {color};
        border-radius:10px;
        padding:0.9rem 1.1rem;
        margin-bottom:0.7rem;
        display:flex;
        align-items:flex-start;
        gap:0.8rem;
    ">
        <div style="
            min-width:28px;height:28px;
            background:linear-gradient(135deg,{color},{color}99);
            border-radius:50%;
            display:flex;align-items:center;justify-content:center;
            font-size:0.72rem;font-weight:700;color:white;
            margin-top:1px;flex-shrink:0;
        ">Q{index}</div>
        <div style="font-size:0.95rem;color:#CBD5E1;line-height:1.55;font-weight:500;">{question}</div>
    </div>
    """, unsafe_allow_html=True)


def render_progress_tracker(answered, total):
    pct = int((answered / total) * 100) if total > 0 else 0
    color = "#14B8A6" if pct == 100 else "#6366F1"
    status = "✅ All answered!" if pct == 100 else f"{answered}/{total} answered"
    st.markdown(f"""
    <div style="
        background:#0D1117;
        border:1px solid rgba(255,255,255,0.06);
        border-radius:10px;
        padding:1rem 1.2rem;
        margin-bottom:1rem;
    ">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.5rem;">
            <span style="font-size:0.82rem;font-weight:600;color:#94A3B8;">📊 Answer Progress</span>
            <span style="font-size:0.82rem;font-weight:700;color:{color};">{status}</span>
        </div>
        <div style="background:#161B27;border-radius:99px;height:6px;overflow:hidden;">
            <div style="
                width:{pct}%;
                height:100%;
                background:linear-gradient(90deg,{color},{color}99);
                border-radius:99px;
                transition:width 0.4s ease;
            "></div>
        </div>
        <div style="display:flex;justify-content:space-between;margin-top:0.4rem;">
            <span style="font-size:0.72rem;color:#334155;">0</span>
            <span style="font-size:0.72rem;color:#334155;">{total}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_evaluation_header(score, difficulty, mode):
    color, bg = DIFFICULTY_COLORS.get(difficulty, ("#6366F1", "rgba(99,102,241,0.1)"))
    score_num = float(score) if score != "N/A" else 0
    score_color = "#14B8A6" if score_num >= 7 else "#F59E0B" if score_num >= 4 else "#F43F5E"
    grade = "Excellent" if score_num >= 9 else "Good" if score_num >= 7 else "Average" if score_num >= 5 else "Needs Work"

    st.markdown(f"""
    <div style="
        background:linear-gradient(135deg,rgba(99,102,241,0.12),rgba(139,92,246,0.08),rgba(20,184,166,0.06));
        border:1px solid rgba(99,102,241,0.2);
        border-radius:16px;
        padding:2rem;
        text-align:center;
        margin-bottom:1.2rem;
        position:relative;overflow:hidden;
    ">
        <div style="
            position:absolute;top:-40px;right:-40px;width:150px;height:150px;
            background:radial-gradient(circle,{score_color}20,transparent 70%);
            border-radius:50%;
        "></div>
        <div style="position:relative;">
            <div style="font-size:0.78rem;font-weight:600;color:#475569;letter-spacing:0.1em;text-transform:uppercase;margin-bottom:0.5rem;">
                Overall Score
            </div>
            <div style="
                font-size:5rem;font-weight:900;
                color:{score_color};
                line-height:1;margin-bottom:0.3rem;
                text-shadow:0 0 40px {score_color}50;
            ">{score}</div>
            <div style="font-size:1.1rem;color:#94A3B8;margin-bottom:1rem;">out of 10</div>
            <div style="display:flex;justify-content:center;gap:0.6rem;flex-wrap:wrap;">
                <span style="
                    background:{score_color}20;border:1px solid {score_color}40;
                    border-radius:20px;padding:0.3rem 0.9rem;
                    font-size:0.82rem;font-weight:700;color:{score_color};
                ">{grade}</span>
                <span style="
                    background:{bg};border:1px solid {color}40;
                    border-radius:20px;padding:0.3rem 0.9rem;
                    font-size:0.82rem;font-weight:600;color:{color};
                ">{difficulty}</span>
                <span style="
                    background:rgba(148,163,184,0.1);border:1px solid rgba(148,163,184,0.2);
                    border-radius:20px;padding:0.3rem 0.9rem;
                    font-size:0.82rem;font-weight:600;color:#94A3B8;
                ">{MODE_ICONS.get(mode,'')} {mode}</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_feedback_card(icon, title, content, color, bg_color):
    bullet_html = "".join(
        f'<div style="display:flex;gap:0.5rem;align-items:flex-start;margin-bottom:0.5rem;">'
        f'<span style="color:{color};font-size:0.9rem;margin-top:1px;flex-shrink:0;">•</span>'
        f'<span style="color:#94A3B8;font-size:0.9rem;line-height:1.55;">{line.lstrip("•- ").strip()}</span>'
        f'</div>'
        for line in content.split("\n") if line.strip()
    )
    st.markdown(f"""
    <div style="
        background:{bg_color};
        border:1px solid {color}25;
        border-left:3px solid {color};
        border-radius:12px;
        padding:1.2rem 1.4rem;
        margin-bottom:0.8rem;
    ">
        <div style="display:flex;align-items:center;gap:0.5rem;margin-bottom:0.8rem;">
            <span style="font-size:1rem;">{icon}</span>
            <span style="font-weight:700;font-size:0.95rem;color:{color};">{title}</span>
        </div>
        {bullet_html}
    </div>
    """, unsafe_allow_html=True)


def render_performance_chart(questions, q_scores, difficulty):
    """Render a per-question score bar chart using Streamlit native bar_chart."""
    import pandas as pd

    render_section_header("📈", "Performance Breakdown", "Score per question")
    color, _ = DIFFICULTY_COLORS.get(difficulty, ("#6366F1", ""))

    # Build horizontal bar display using markdown
    for i, (q, score) in enumerate(zip(questions, q_scores), 1):
        pct = (score / 10) * 100
        s_color = "#14B8A6" if score >= 7 else "#F59E0B" if score >= 4 else "#F43F5E"
        short_q = (q[:65] + "…") if len(q) > 65 else q
        st.markdown(f"""
        <div style="margin-bottom:0.7rem;">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.3rem;">
                <span style="font-size:0.8rem;color:#64748B;max-width:80%;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;">Q{i}: {short_q}</span>
                <span style="font-size:0.85rem;font-weight:700;color:{s_color};">{score}/10</span>
            </div>
            <div style="background:#161B27;border-radius:99px;height:8px;overflow:hidden;">
                <div style="
                    width:{pct}%;height:100%;
                    background:linear-gradient(90deg,{s_color},{s_color}80);
                    border-radius:99px;
                "></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Pandas bar chart for summary
    df = pd.DataFrame({
        "Question": [f"Q{i}" for i in range(1, len(q_scores) + 1)],
        "Score": q_scores,
    }).set_index("Question")

    st.markdown("<div style='margin-top:1rem;'>", unsafe_allow_html=True)
    st.bar_chart(df, color=color, height=220)
    st.markdown("</div>", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────
# Validation
# ──────────────────────────────────────────────────────────────
def validate_profile(name, role, skills):
    if not name.strip():
        st.warning("⚠️ Please enter your **Full Name**.")
        return False
    if not role:
        st.warning("⚠️ Please select a **Target Role**.")
        return False
    if not skills:
        st.warning("⚠️ Please select at least one **Skill**.")
        return False
    return True


def validate_answers(answers, questions):
    if not questions:
        st.warning("⚠️ Please **Generate Questions** first.")
        return False
    missing = [i + 1 for i, a in enumerate(answers) if not a.strip()]
    if missing:
        st.warning(f"⚠️ Missing answers for: **{', '.join(f'Q{n}' for n in missing)}**")
        return False
    return True


# ──────────────────────────────────────────────────────────────
# Session State
# ──────────────────────────────────────────────────────────────
def init_state():
    defaults = {
        "questions": [],
        "answers": [],
        "evaluation": None,
        "generated": False,
        "show_chart": False,
        "last_difficulty": "Medium",
        "last_mode": "Technical",
        "last_count": 5,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


# ──────────────────────────────────────────────────────────────
# Main App
# ──────────────────────────────────────────────────────────────
def main():
    apply_styles()
    init_state()
    render_sidebar()
    render_hero()
    render_metric_cards()

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    # ── Gemini model ──
    model = get_model()

    # ════════════════════════════════════════════
    # SECTION 1 — Candidate Profile
    # ════════════════════════════════════════════
    render_section_header("👤", "Candidate Profile", "Tell us about yourself and your target role")

    with st.container():
        st.markdown("""
        <div style="background:#0D1117;border:1px solid rgba(255,255,255,0.06);border-radius:14px;padding:1.6rem 1.6rem 0.5rem;">
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Full Name", placeholder="e.g. Aisha Sharma",
                                 help="Your name as on your resume")
        with col2:
            role = st.selectbox("Target Role", options=[""] + ROLES,
                                format_func=lambda x: "— Select a role —" if x == "" else x,
                                help="The job role you are preparing to interview for")

        skills = st.multiselect(
            "Skills",
            options=SKILLS,
            default=[],
            placeholder="Search and select your skills…",
            help="Select all skills relevant to your profile",
        )

        st.markdown("</div>", unsafe_allow_html=True)

    # ════════════════════════════════════════════
    # SECTION 2 — Interview Configuration
    # ════════════════════════════════════════════
    st.markdown("<div style='height:0.3rem'></div>", unsafe_allow_html=True)
    render_section_header("⚙️", "Interview Configuration", "Customise your session settings")

    with st.container():
        st.markdown("""
        <div style="background:#0D1117;border:1px solid rgba(255,255,255,0.06);border-radius:14px;padding:1.6rem 1.6rem 1rem;">
        """, unsafe_allow_html=True)

        cfg1, cfg2, cfg3 = st.columns([2, 2, 1])
        with cfg1:
            difficulty = st.radio(
                "Difficulty Level",
                options=DIFFICULTIES,
                index=DIFFICULTIES.index(st.session_state.last_difficulty),
                horizontal=True,
            )
        with cfg2:
            mode = st.radio(
                "Interview Mode",
                options=MODES,
                index=MODES.index(st.session_state.last_mode),
                horizontal=True,
            )
        with cfg3:
            count = st.slider(
                "Questions",
                min_value=5, max_value=15,
                value=st.session_state.last_count,
                step=1,
            )

        st.markdown("</div>", unsafe_allow_html=True)

    # Save config to session state
    st.session_state.last_difficulty = difficulty
    st.session_state.last_mode = mode
    st.session_state.last_count = count

    # ════════════════════════════════════════════
    # ACTION BUTTONS
    # ════════════════════════════════════════════
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
    btn1, btn2, btn3 = st.columns([3, 3, 1])
    with btn1:
        gen_clicked = st.button(f"⚡ Generate {count} Questions  ·  {MODE_ICONS.get(mode,'')} {mode}  ·  {difficulty}", key="btn_gen")
    with btn2:
        eval_clicked = st.button("🧠 Evaluate All Answers", key="btn_eval")
    with btn3:
        if st.session_state.evaluation:
            st.session_state.show_chart = st.toggle("📈 Chart", value=st.session_state.show_chart)

    # ── Generate ──────────────────────────────
    if gen_clicked:
        if not model:
            st.stop()
        if not validate_profile(name, role, skills):
            st.stop()

        with st.spinner(f"🔍 Crafting {count} {difficulty} {mode} questions for {role}…"):
            questions = generate_questions(model, role, skills, difficulty, mode, count)

        if questions:
            st.session_state.questions = questions
            st.session_state.answers = [""] * len(questions)
            st.session_state.generated = True
            st.session_state.evaluation = None
            st.session_state.show_chart = False
            st.success(f"✅ {len(questions)} questions generated for **{name}** · **{role}** · **{difficulty}** · **{mode}**")
        else:
            st.error("❌ No questions returned. Please try again.")

    # ════════════════════════════════════════════
    # SECTION 3 — Questions & Answers
    # ════════════════════════════════════════════
    if st.session_state.generated and st.session_state.questions:
        questions = st.session_state.questions

        render_section_header(
            "❓", "Interview Questions",
            f"{len(questions)} questions  ·  {st.session_state.last_difficulty}  ·  {MODE_ICONS.get(st.session_state.last_mode,'')} {st.session_state.last_mode}"
        )

        st.markdown("""
        <div style="background:#0D1117;border:1px solid rgba(255,255,255,0.06);border-radius:14px;padding:1.4rem 1.4rem 0.5rem;margin-bottom:1rem;">
        """, unsafe_allow_html=True)
        for i, q in enumerate(questions, 1):
            render_question_card(i, q, st.session_state.last_difficulty)
        st.markdown("</div>", unsafe_allow_html=True)

        # ── Answers ────────────────────────────
        render_section_header("✍️", "Your Answers", "Type your response for each question")

        answers = []
        answered_count = 0

        st.markdown("""
        <div style="background:#0D1117;border:1px solid rgba(255,255,255,0.06);border-radius:14px;padding:1.4rem 1.4rem 0.8rem;">
        """, unsafe_allow_html=True)

        for i, q in enumerate(questions):
            # Restore previously typed answer if available
            saved = st.session_state.answers[i] if i < len(st.session_state.answers) else ""
            ans = st.text_area(
                label=f"Answer to Q{i+1}",
                value=saved,
                placeholder=f"Type your answer for Question {i+1}…",
                key=f"ans_{i}",
                height=110,
            )
            answers.append(ans)
            if ans.strip():
                answered_count += 1

        st.markdown("</div>", unsafe_allow_html=True)

        st.session_state.answers = answers

        # Progress tracker
        render_progress_tracker(answered_count, len(questions))

    # ── Evaluate ──────────────────────────────
    if eval_clicked:
        if not model:
            st.stop()
        if not validate_profile(name, role, skills):
            st.stop()
        if not validate_answers(st.session_state.answers, st.session_state.questions):
            st.stop()

        qa_pairs = [
            {"question": q, "answer": a}
            for q, a in zip(st.session_state.questions, st.session_state.answers)
        ]
        with st.spinner("🧠 Gemini AI is evaluating your answers…"):
            evaluation = evaluate_answers(
                model, role, skills,
                st.session_state.last_difficulty,
                st.session_state.last_mode,
                qa_pairs,
            )

        if evaluation:
            st.session_state.evaluation = evaluation
            st.success(f"✅ Evaluation complete for **{name}**!")

    # ════════════════════════════════════════════
    # SECTION 4 — Evaluation Results
    # ════════════════════════════════════════════
    if st.session_state.evaluation:
        ev = st.session_state.evaluation
        diff = st.session_state.last_difficulty
        imode = st.session_state.last_mode

        render_section_header("📊", "Evaluation Results", "Your AI-powered interview performance report")

        # Score card
        render_evaluation_header(ev["score"], diff, imode)

        # 3-column feedback cards
        fc1, fc2, fc3 = st.columns(3)
        with fc1:
            render_feedback_card(
                "💪", "Strengths",
                ev.get("strengths", "No data."),
                "#14B8A6", "rgba(20,184,166,0.06)"
            )
        with fc2:
            render_feedback_card(
                "⚠️", "Areas to Improve",
                ev.get("weaknesses", "No data."),
                "#F43F5E", "rgba(244,63,94,0.06)"
            )
        with fc3:
            render_feedback_card(
                "🚀", "Suggestions",
                ev.get("suggestions", "No data."),
                "#6366F1", "rgba(99,102,241,0.06)"
            )

        # Performance chart
        if st.session_state.show_chart and ev.get("question_scores"):
            st.markdown("""
            <div style="background:#0D1117;border:1px solid rgba(255,255,255,0.06);border-radius:14px;padding:1.4rem;margin-top:0.5rem;">
            """, unsafe_allow_html=True)
            render_performance_chart(
                st.session_state.questions,
                ev["question_scores"],
                diff
            )
            st.markdown("</div>", unsafe_allow_html=True)

        # Retry nudge
        st.markdown("""
        <div style="text-align:center;padding:1rem 0 0.5rem;">
            <div style="font-size:0.82rem;color:#334155;">
                Want to improve? Adjust your difficulty or mode and generate a new session above.
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── Footer ────────────────────────────────
    st.markdown("""
    <div style="
        text-align:center;
        padding:2.5rem 0 1rem;
        border-top:1px solid rgba(255,255,255,0.04);
        margin-top:2rem;
    ">
        <div style="font-size:0.78rem;color:#1E293B;">
            🎯 AI Interview Assistant &nbsp;·&nbsp; v2.0 Premium
            &nbsp;·&nbsp; Powered by <span style="color:#6366F1;">Google Gemini 2.0 Flash</span>
            &nbsp;·&nbsp; Built with Streamlit
        </div>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
