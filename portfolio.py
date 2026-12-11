"""Classic dark-editorial Data Science & Analytics portfolio for Vinod G M."""

from __future__ import annotations

import base64
import html
from pathlib import Path
import textwrap
import streamlit as st

st.set_page_config(
    page_title="Vinod G M | Data Science & Analytics Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

APP_DIR = Path(__file__).resolve().parent
DEFAULT_PHOTO_CANDIDATES = (
    "linkedin_profile.jpg",
    "linkedin_profile.jpeg",
    "linkedin_profile.png",
    "linkedin_profile.webp",
)

PROFILE = {
    "name": "Vinod G M",
    "eyebrow": "Hey, I'm Vinod G M",
    "hero_line_1": "Data Scientist",
    "hero_line_2": "& Analyst",
    "motto_prefix": "Complex data should feel ",
    "motto_accent": "effortless.",
    "bio": (
        "With 1 year of industrial experience at Bharat Electronics Limited (BEL) and a B.E. "
        "in Information Science (2024), I build SQL pipelines, Power BI dashboards, and RoBERTa "
        "NLP models that turn complex data into clear, high-impact decisions."
    ),
    "location": "Bengaluru / Maddur, Karnataka, India",
    "email": "vinodgm2002@gmail.com",
    "phone": "+91 8217323116",
    "github": "https://github.com/Vinodgm2106",
    "linkedin": "https://www.linkedin.com/in/vinod-g-m-83410327b/",
}

HERO_PILLARS = [
    ("#01", "Python & SQL Analytics"),
    ("#02", "Machine Learning & NLP"),
    ("#03", "Power BI & Executive BI"),
    ("#04", "Interactive Streamlit Apps"),
]

EXPERIENCE = [
    {
        "title": "Graduate Apprentice Trainee (GAPP)",
        "org": "Bharat Electronics Limited (BEL), Jalahalli",
        "location": "Bengaluru, Karnataka",
        "period": "08/2025 – 08/2026",
        "badge": "Completed",
        "highlights": [
            "Assisted in data analysis, preprocessing, and technical reporting for engineering and project-related tasks.",
            "Applied Python, SQL, and Machine Learning workflows to analyze structured industrial datasets and generate insights.",
            "Supported data-driven decision-making through analytical workflows and dashboards using Power BI and Advanced Excel.",
            "Collaborated with cross-functional technical teams on automation, documentation, and predictive analytics.",
        ],
        "tags": ["Python", "SQL", "Machine Learning", "Power BI", "Excel"],
    },
    {
        "title": "Data Science & Data Analytics Trainee",
        "org": "Besant Technologies, BTM Layout",
        "location": "Bengaluru, Karnataka",
        "period": "11/2024 – 10/2025",
        "badge": "Training & Projects",
        "highlights": [
            "Built end-to-end BI reporting solutions in Power BI using Power Query, star-schema modeling, and custom DAX measures.",
            "Developed and deployed deep learning LSTM time-series forecasting models with live yfinance integration in Streamlit.",
            "Completed structured training across Python, SQL, Machine Learning, Deep Learning, Tableau, and statistical analysis.",
        ],
        "tags": ["Power BI", "DAX", "LSTM", "Streamlit", "SQL", "Tableau"],
    },
    {
        "title": "B.E. in Information Science & Engineering",
        "org": "Maharaja Institute Of Technology, Mysore",
        "location": "Mysore, Karnataka",
        "period": "2020 – 07/2024",
        "badge": "Academic Foundation",
        "highlights": [
            "Published research in IRJMETS on real-time Face Emotion Recognition using OpenCV, TensorFlow, and Keras.",
            "Architected normalized 3NF MySQL relational databases with stored procedures, triggers, CTEs, and window functions.",
        ],
        "tags": ["TensorFlow", "Keras", "OpenCV", "MySQL", "IRJMETS"],
    },
]

FILTER_CATEGORIES = [
    "All",
    "NLP & Deep Learning",
    "Data Analytics & BI",
    "Streamlit Apps",
]

PROJECTS = [
    {
        "title": "Emotion-Detection-Transformer",
        "subtitle": "28-Class NLP Emotion Classifier at Scale",
        "org": "Bharat Electronics Limited",
        "date": "02/2026",
        "categories": ["NLP & Deep Learning"],
        "metric": "1M+ Pseudo-Labeled Samples",
        "summary": (
            "End-to-end NLP transformer pipeline classifying 28 fine-grained human "
            "emotions from text using RoBERTa and GoEmotions."
        ),
        "bullets": [
            "Trained a RoBERTa-based multi-class classifier on GoEmotions with weighted F1-score optimization.",
            "Implemented teacher-student pseudo-labeling to scale training data to over 1M+ samples.",
            "Built a real-time inference pipeline outputting emotion predictions with calibrated confidence scores.",
        ],
        "stack": ["Python", "PyTorch", "HuggingFace", "RoBERTa", "Pandas", "Scikit-learn"],
    },
    {
        "title": "EcoPredict – Environmental ML Platform",
        "subtitle": "Uncertainty-Aware Geospatial Risk Analytics",
        "org": "Bharat Electronics Limited",
        "date": "10/2025",
        "categories": ["Streamlit Apps"],
        "metric": "Mapbox + Uncertainty AI",
        "summary": (
            "Environmental risk prediction platform combining median-imputation data "
            "validation, Random Forest modeling, and interactive geospatial maps."
        ),
        "bullets": [
            "Trained a Random Forest classifier on air quality (PM2.5, NO2) and weather features with median imputation.",
            "Estimated tree-ensemble prediction uncertainty and permutation feature importance.",
            "Deployed an interactive Streamlit app with Mapbox geospatial risk maps, ROC-AUC, and confusion diagnostics.",
        ],
        "stack": ["Python", "Random Forest", "Streamlit", "Plotly", "Mapbox", "Scikit-learn"],
    },
    {
        "title": "Stock Price Prediction LSTM App",
        "subtitle": "Live Time-Series Financial Forecasting",
        "org": "Besant Technologies",
        "date": "04/2025",
        "categories": ["Streamlit Apps", "NLP & Deep Learning"],
        "metric": "Live yfinance + LSTM",
        "summary": (
            "Deep learning time-series forecasting application delivering next-day "
            "closing price predictions and interactive candlestick analytics."
        ),
        "bullets": [
            "Integrated live stock market feeds via Yahoo Finance API (yfinance) with data validation and retry logic.",
            "Trained LSTM neural networks evaluated with RMSE and MAE error metrics.",
            "Built interactive Plotly candlestick & actual-vs-predicted charts inside a cached, production-safe Streamlit app.",
        ],
        "stack": ["Python", "LSTM", "Deep Learning", "yfinance", "Plotly", "Streamlit"],
    },
    {
        "title": "Pizza Sales Performance Dashboard",
        "subtitle": "Executive Retail Revenue & Order Intelligence",
        "org": "Besant Technologies",
        "date": "12/2024",
        "categories": ["Data Analytics & BI"],
        "metric": "$817.9K Revenue • 21K Orders",
        "summary": (
            "Interactive Power BI executive dashboard uncovering revenue drivers, "
            "peak order windows, and product-tier performance across 49K pizzas sold."
        ),
        "bullets": [
            "Tracked $817.9K total revenue, 21K orders, and 49K units sold with Power Query transformations.",
            "Authored custom DAX measures revealing weekend demand surges and top Classic/Large categories.",
            "Designed drill-down visuals isolating the top 5 and bottom 5 products by revenue and order volume.",
        ],
        "stack": ["Power BI", "Power Query", "DAX", "Excel"],
    },
    {
        "title": "SmartRoad AI – Traffic & Road Analytics",
        "subtitle": "Computer Vision Road Safety & Defect Monitoring",
        "org": "Bharat Electronics Limited",
        "date": "01/2026",
        "categories": ["Streamlit Apps", "NLP & Deep Learning"],
        "metric": "Real-Time CV Pipeline",
        "summary": (
            "End-to-end computer vision and spatial analytics platform for detecting "
            "road defects, traffic density, and automated maintenance risk scores."
        ),
        "bullets": [
            "Built a computer vision pipeline to detect road surface defects, traffic density, and vehicle flow.",
            "Implemented automated risk scoring and spatial mapping to prioritize road maintenance alerts.",
            "Developed an interactive Streamlit monitoring dashboard (dashboard/app.py) for live operational analytics.",
        ],
        "stack": ["Python", "Computer Vision", "Streamlit", "Spatial Mapping"],
    },
    {
        "title": "Face Emotion Recognition",
        "subtitle": "Real-Time Facial Expression Classification",
        "org": "Maharaja Institute Of Technology",
        "date": "02/2024",
        "categories": ["NLP & Deep Learning"],
        "metric": "Published in IRJMETS",
        "summary": (
            "Deep learning computer vision system classifying human facial emotions "
            "in real time from webcam video feeds for HCI and behavioral analysis."
        ),
        "bullets": [
            "Published research paper in IRJMETS detailing architecture, preprocessing, and evaluation outcomes.",
            "Processed facial frames with OpenCV and trained CNN models using TensorFlow and Keras.",
            "Implemented real-time webcam inference supporting education and human-computer interaction use cases.",
        ],
        "stack": ["Python", "OpenCV", "TensorFlow", "Keras", "Deep Learning"],
    },
    {
        "title": "Car Sales Performance Dashboard",
        "subtitle": "Multi-Region Automotive YoY Analytics",
        "org": "Besant Technologies",
        "date": "11/2024",
        "categories": ["Data Analytics & BI"],
        "metric": "YoY Growth DAX",
        "summary": (
            "Interactive Power BI reporting suite monitoring multi-region automotive "
            "sales volume, revenue trends, and regional market growth."
        ),
        "bullets": [
            "Cleaned and modeled multi-region vehicle sales data in Power Query with custom YoY growth DAX measures.",
            "Designed bar charts, trend lines, and geospatial maps highlighting top-performing car models.",
        ],
        "stack": ["Power BI", "Power Query", "DAX", "Excel"],
    },
    {
        "title": "Hospital & Employee Relational DB System",
        "subtitle": "Normalized 3NF Enterprise SQL Architecture",
        "org": "Maharaja Institute Of Technology",
        "date": "05/2024",
        "categories": ["Data Analytics & BI"],
        "metric": "3NF + Stored Procedures",
        "summary": (
            "Normalized relational database system automating hospital and HR records "
            "with advanced analytical querying and integrity enforcement."
        ),
        "bullets": [
            "Designed 3NF schemas with primary/foreign keys and indexing for hospital and HR operations.",
            "Wrote complex SQL queries with joins, CTEs, and window functions alongside stored procedures, triggers, and views.",
        ],
        "stack": ["MySQL", "SQL", "MySQL Workbench", "CTEs & Window Functions"],
    },
]

SKILL_GROUPS = [
    {
        "title": "Programming & Data Engineering",
        "num": "01",
        "items": ["Python", "SQL", "MySQL", "Pandas", "NumPy", "Data Preprocessing"],
    },
    {
        "title": "BI & Data Visualization",
        "num": "02",
        "items": ["Power BI", "Tableau", "Advanced Excel", "DAX & Power Query", "Plotly", "Mapbox"],
    },
    {
        "title": "AI, ML & Deep Learning",
        "num": "03",
        "items": ["PyTorch", "HuggingFace", "TensorFlow & Keras", "Scikit-learn", "OpenCV", "LSTM & NLP"],
    },
    {
        "title": "Apps, Tools & Core Strengths",
        "num": "04",
        "items": ["Streamlit", "Git & GitHub", "Analytical Thinking", "Problem Solving", "Leadership", "EN / KN / HI"],
    },
]

EDUCATION = [
    {
        "degree": "Data Science & Data Analytics",
        "school": "Besant Technologies, Bangalore",
        "year": "10/2025",
    },
    {
        "degree": "Bachelor of Engineering (Information Science & Engineering)",
        "school": "Maharaja Institute Of Technology, Mysore",
        "year": "07/2024",
    },
    {
        "degree": "XII (PCMB)",
        "school": "Rotary Composite PU College, Mandya",
        "year": "03/2020",
    },
    {
        "degree": "X (Secondary School)",
        "school": "Morarji Desai Residential School, Maddur",
        "year": "04/2018",
    },
]

CERTIFICATIONS = [
    {
        "name": "IRJMETS Research Publication — Face Emotion Recognition",
        "issuer": "International Research Journal of Modernization in Engineering Technology and Science",
        "year": "2024",
    },
    {
        "name": "Accenture Data Analytics and Visualization Job Simulation",
        "issuer": "Accenture / Forage",
        "year": "05/2025",
    },
    {
        "name": "Data Science Certificate",
        "issuer": "Besant Technologies, Bangalore",
        "year": "03/2025",
    },
    {
        "name": "Power BI Job Simulation Certificate",
        "issuer": "Forage Learning",
        "year": "09/2024",
    },
    {
        "name": "Data Mining Certificate",
        "issuer": "Great Learning",
        "year": "06/2023",
    },
]


def clean_html(raw: str) -> str:
    """Strip leading indentation per line so Streamlit Markdown never renders HTML as code."""
    return "\n".join(line.lstrip() for line in textwrap.dedent(raw).splitlines() if line.strip())


@st.cache_data(show_spinner=False)
def load_local_photo_data_uri() -> str | None:
    """Load the local LinkedIn profile photo as a base64 data URI."""
    for name in DEFAULT_PHOTO_CANDIDATES:
        path = APP_DIR / name
        if path.is_file():
            ext = path.suffix.lower().lstrip(".")
            mime = "jpeg" if ext in {"jpg", "jpeg"} else ext
            encoded = base64.b64encode(path.read_bytes()).decode("ascii")
            return f"data:image/{mime};base64,{encoded}"
    return None


def build_resume_html() -> str:
    """Generate a clean, printable HTML resume derived from the portfolio data."""
    exp_blocks = "".join(
        f"""
        <div class="item">
          <div class="item-head">
            <strong>{html.escape(e["title"])}</strong> — {html.escape(e["org"])}
            <span>{html.escape(e["period"])}</span>
          </div>
          <ul>{"".join(f"<li>{html.escape(b)}</li>" for b in e["highlights"])}</ul>
        </div>
        """
        for e in EXPERIENCE[:2]
    )
    proj_blocks = "".join(
        f"""
        <div class="item">
          <div class="item-head">
            <strong>{html.escape(p["title"])}</strong> | {", ".join(html.escape(s) for s in p["stack"])}
            <span>{html.escape(p["date"])}</span>
          </div>
          <ul>{"".join(f"<li>{html.escape(b)}</li>" for b in p["bullets"])}</ul>
        </div>
        """
        for p in PROJECTS[:6]
    )
    edu_blocks = "".join(
        f"<div class='row'><span><strong>{html.escape(ed['degree'])}</strong>, {html.escape(ed['school'])}</span><span>{html.escape(ed['year'])}</span></div>"
        for ed in EDUCATION
    )
    cert_blocks = "".join(
        f"<div class='row'><span>{html.escape(c['name'])} ({html.escape(c['issuer'])})</span><span>{html.escape(c['year'])}</span></div>"
        for c in CERTIFICATIONS
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Vinod G M - Resume</title>
<style>
  body {{ font-family: 'Segoe UI', Arial, sans-serif; color: #0f172a; max-width: 850px; margin: 28px auto; padding: 0 24px; line-height: 1.45; font-size: 13.5px; }}
  h1 {{ margin: 0; font-size: 24px; letter-spacing: 0.5px; color: #0f172a; }}
  .sub {{ color: #1d4ed8; font-weight: 600; margin-top: 2px; }}
  .contact {{ font-size: 12.5px; color: #334155; margin: 6px 0 14px; }}
  h2 {{ font-size: 13px; text-transform: uppercase; letter-spacing: 1px; color: #1d4ed8; border-bottom: 1.5px solid #cbd5e1; padding-bottom: 3px; margin: 14px 0 8px; }}
  .item {{ margin-bottom: 9px; }}
  .item-head {{ display: flex; justify-content: space-between; gap: 12px; }}
  ul {{ margin: 4px 0 0 18px; padding: 0; }}
  li {{ margin-bottom: 2px; }}
  .row {{ display: flex; justify-content: space-between; margin-bottom: 4px; }}
  @media print {{ body {{ margin: 12px auto; }} }}
</style>
</head>
<body>
  <h1>{html.escape(PROFILE["name"])}</h1>
  <div class="sub">Data Science &amp; Analytics | Python, SQL, ML &amp; Power BI</div>
  <div class="contact">
    {html.escape(PROFILE["phone"])} &bull; {html.escape(PROFILE["location"])} &bull;
    {html.escape(PROFILE["email"])} &bull; {html.escape(PROFILE["github"])} &bull; {html.escape(PROFILE["linkedin"])}
  </div>
  <p>{html.escape(PROFILE["bio"])}</p>
  <h2>Skills</h2>
  <p><strong>Tools &amp; Languages:</strong> Python, SQL, MySQL, Power BI (DAX, Power Query), Tableau, Advanced Excel, PyTorch, HuggingFace, TensorFlow, Keras, Scikit-learn, OpenCV, Streamlit, Plotly.</p>
  <h2>Experience</h2>
  {exp_blocks}
  <h2>Key Projects</h2>
  {proj_blocks}
  <h2>Education</h2>
  {edu_blocks}
  <h2>Certifications &amp; Publications</h2>
  {cert_blocks}
</body>
</html>"""


def inject_styles(photo_uri: str | None) -> None:
    """Inject classic obsidian-editorial CSS with blue studio lighting."""
    bg_photo_css = (
        f"background-image: url('{photo_uri}');"
        if photo_uri
        else "background: radial-gradient(circle at 55% 30%, rgba(59, 130, 246, 0.18), #08080c 60%);"
    )
    st.markdown(
        clean_html(f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap');

        :root {{
            --bg-canvas: #07070b;
            --bg-surface: rgba(14, 17, 26, 0.84);
            --bg-surface-hover: rgba(20, 26, 40, 0.94);
            --bg-glass: rgba(255, 255, 255, 0.04);
            --border-subtle: rgba(255, 255, 255, 0.10);
            --border-accent: rgba(59, 130, 246, 0.48);
            --accent: #3b82f6;
            --accent-warm: #60a5fa;
            --accent-glow: rgba(59, 130, 246, 0.24);
            --text-primary: #fafaf9;
            --text-secondary: #a1a1aa;
            --text-muted: #71717a;
        }}

        html {{
            scroll-behavior: smooth;
        }}

        .stApp {{
            background:
                radial-gradient(circle at 50% -8%, rgba(59, 130, 246, 0.16), transparent 44%),
                radial-gradient(circle at 85% 35%, rgba(37, 99, 235, 0.10), transparent 40%),
                linear-gradient(180deg, #07080d 0%, #0a0d15 55%, #06070b 100%);
            color: var(--text-primary);
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            overflow-x: hidden;
        }}

        [data-testid="stHeader"] {{
            background: transparent;
        }}

        #MainMenu, footer, [data-testid="stToolbar"] {{
            visibility: hidden;
        }}

        .block-container {{
            max-width: 1220px;
            padding-top: 1rem;
            padding-bottom: 3.5rem;
            position: relative;
            z-index: 2;
        }}

        /* Subtle Ambient Page Backdrop */
        .page-backdrop {{
            position: fixed;
            inset: 0;
            z-index: 0;
            pointer-events: none;
            overflow: hidden;
        }}
        .page-backdrop-img {{
            position: absolute;
            inset: -5%;
            {bg_photo_css}
            background-size: cover;
            background-position: 54% 16%;
            filter: blur(26px) saturate(0.85) brightness(0.24);
            transform: scale(1.08);
            animation: slowAmbient 24s ease-in-out infinite alternate;
        }}
        .page-backdrop-veil {{
            position: absolute;
            inset: 0;
            background:
                radial-gradient(circle at 52% 24%, rgba(59, 130, 246, 0.12), transparent 48%),
                linear-gradient(180deg, rgba(7, 8, 13, 0.72) 0%, rgba(7, 8, 13, 0.92) 55%, #07080d 100%);
        }}

        @keyframes slowAmbient {{
            0% {{ transform: scale(1.06) translate3d(0, 0, 0); }}
            100% {{ transform: scale(1.12) translate3d(-12px, 8px, 0); }}
        }}
        @keyframes portraitBreathe {{
            0% {{ transform: scale(1.02) translateY(0px); }}
            100% {{ transform: scale(1.07) translateY(-6px); }}
        }}
        @keyframes fadeSlideUp {{
            from {{ opacity: 0; transform: translateY(18px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        /* ================= CLASSIC EDITORIAL HERO STAGE ================= */
        .hero-stage {{
            position: relative;
            overflow: hidden;
            border-radius: 26px;
            border: 1px solid rgba(255, 255, 255, 0.12);
            background:
                radial-gradient(circle at 56% 38%, rgba(59, 130, 246, 0.28), transparent 46%),
                radial-gradient(circle at 72% 62%, rgba(37, 99, 235, 0.16), transparent 44%),
                linear-gradient(135deg, #0a0b12 0%, #0d1220 52%, #07080d 100%);
            box-shadow:
                0 32px 80px rgba(0, 0, 0, 0.78),
                0 0 65px rgba(59, 130, 246, 0.14),
                inset 0 1px 0 rgba(255, 255, 255, 0.08);
            padding: 24px 34px 0;
            margin-bottom: 18px;
            animation: fadeSlideUp 0.7s ease-out both;
        }}

        /* Top Bar Inside Hero Stage */
        .hero-topbar {{
            position: relative;
            z-index: 4;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 14px;
            margin-bottom: 36px;
        }}
        .brand-mark {{
            display: inline-flex;
            align-items: center;
            gap: 11px;
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-weight: 700;
            font-size: 1.02rem;
            color: var(--text-primary);
            letter-spacing: -0.01em;
        }}
        .brand-dot {{
            width: 24px;
            height: 24px;
            border-radius: 50%;
            background: radial-gradient(circle at 35% 35%, #93c5fd, var(--accent) 62%, #1e40af 100%);
            box-shadow: 0 0 18px rgba(59, 130, 246, 0.65);
            display: inline-flex;
            align-items: center;
            justify-content: center;
        }}
        .brand-dot::after {{
            content: "";
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #09090d;
        }}
        .top-nav {{
            display: flex;
            align-items: center;
            flex-wrap: wrap;
            gap: 22px;
        }}
        .top-nav a {{
            color: var(--text-secondary);
            text-decoration: none;
            font-size: 0.88rem;
            font-weight: 500;
            transition: color 0.2s ease;
        }}
        .top-nav a:hover {{
            color: var(--text-primary);
        }}
        .connect-pill {{
            display: inline-flex;
            align-items: center;
            gap: 12px;
            padding: 6px 7px 6px 18px;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.06);
            border: 1px solid rgba(255, 255, 255, 0.14);
            color: var(--text-primary) !important;
            text-decoration: none;
            font-size: 0.85rem;
            font-weight: 600;
            transition: all 0.22s ease;
        }}
        .connect-pill:hover {{
            border-color: var(--accent);
            background: rgba(59, 130, 246, 0.16);
            transform: translateY(-1px);
        }}
        .connect-arrow {{
            width: 28px;
            height: 28px;
            border-radius: 50%;
            background: linear-gradient(135deg, #3b82f6, #1d4ed8);
            color: #ffffff;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 0.92rem;
            box-shadow: 0 0 16px rgba(59, 130, 246, 0.55);
        }}

        /* Hero Portrait Backdrop Layer */
        .hero-portrait-layer {{
            position: absolute;
            top: 24px;
            bottom: 0;
            left: 34%;
            width: 40%;
            z-index: 1;
            pointer-events: none;
            display: flex;
            justify-content: center;
            align-items: flex-end;
            overflow: hidden;
            -webkit-mask-image:
                radial-gradient(ellipse 68% 82% at 50% 42%, rgba(0,0,0,1) 44%, rgba(0,0,0,0.4) 72%, rgba(0,0,0,0) 96%);
            mask-image:
                radial-gradient(ellipse 68% 82% at 50% 42%, rgba(0,0,0,1) 44%, rgba(0,0,0,0.4) 72%, rgba(0,0,0,0) 96%);
        }}
        .hero-portrait-img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            object-position: center 10%;
            filter: contrast(1.06) saturate(0.95) brightness(0.92);
            animation: portraitBreathe 16s ease-in-out infinite alternate;
        }}
        .hero-portrait-rim {{
            position: absolute;
            inset: 0;
            background:
                radial-gradient(circle at 65% 28%, rgba(59, 130, 246, 0.26), transparent 52%),
                linear-gradient(90deg, rgba(10, 11, 18, 0.85) 0%, transparent 28%, transparent 72%, rgba(10, 11, 18, 0.82) 100%),
                linear-gradient(180deg, transparent 58%, rgba(8, 10, 16, 0.95) 100%);
            z-index: 2;
        }}

        /* Hero Content Grid (Left Typography + Right Floating Glass KPIs) */
        .hero-body-grid {{
            position: relative;
            z-index: 4;
            display: grid;
            grid-template-columns: 1.25fr 0.75fr 1fr;
            gap: 20px;
            align-items: center;
            min-height: 410px;
            padding-bottom: 24px;
        }}
        .hero-eyebrow {{
            font-size: 0.96rem;
            font-weight: 600;
            color: var(--accent);
            margin-bottom: 10px;
            letter-spacing: 0.01em;
        }}
        .hero-display {{
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: clamp(2.5rem, 4.8vw, 4.1rem);
            font-weight: 800;
            line-height: 1.02;
            letter-spacing: -0.035em;
            color: #ffffff;
            margin: 0 0 18px 0;
            text-shadow: 0 10px 30px rgba(0, 0, 0, 0.65);
        }}
        .hero-motto {{
            font-size: 1.15rem;
            font-weight: 600;
            color: #f4f4f5;
            margin-bottom: 8px;
        }}
        .hero-motto span {{
            color: var(--accent-warm);
            font-family: 'Instrument Serif', Georgia, serif;
            font-style: italic;
            font-size: 1.38rem;
            font-weight: 400;
        }}
        .hero-bio {{
            font-size: 0.92rem;
            line-height: 1.62;
            color: #d4d4d8;
            max-width: 440px;
            margin-bottom: 22px;
        }}
        .hero-links-row {{
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }}
        .hero-social-btn {{
            display: inline-flex;
            align-items: center;
            gap: 7px;
            padding: 8px 15px;
            border-radius: 999px;
            background: rgba(18, 18, 24, 0.78);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.14);
            color: #f4f4f5 !important;
            text-decoration: none;
            font-size: 0.83rem;
            font-weight: 500;
            transition: all 0.2s ease;
        }}
        .hero-social-btn:hover {{
            border-color: var(--accent);
            color: var(--accent-warm) !important;
            transform: translateY(-1px);
        }}

        /* Right Floating Glass KPI Tiles */
        .kpi-cluster {{
            display: flex;
            flex-direction: column;
            gap: 14px;
            align-items: flex-end;
            justify-self: end;
            width: 100%;
            max-width: 340px;
        }}
        .kpi-row-pair {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 14px;
            width: 100%;
        }}
        .kpi-glass {{
            background: rgba(20, 20, 28, 0.58);
            backdrop-filter: blur(16px) saturate(140%);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 16px;
            padding: 15px 17px;
            width: 100%;
            box-shadow: 0 18px 36px rgba(0, 0, 0, 0.42);
            transition: transform 0.25s ease, border-color 0.25s ease;
        }}
        .kpi-glass:hover {{
            transform: translateY(-3px);
            border-color: var(--border-accent);
        }}
        .kpi-glass-top {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 8px;
            margin-bottom: 6px;
        }}
        .kpi-label {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.67rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            color: var(--text-secondary);
        }}
        .kpi-icon {{
            color: var(--accent-warm);
            font-size: 0.88rem;
        }}
        .kpi-value {{
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 1.55rem;
            font-weight: 800;
            color: #ffffff;
            line-height: 1.15;
        }}
        .kpi-sub {{
            font-size: 0.76rem;
            color: #a1a1aa;
            margin-top: 3px;
        }}

        /* Bottom 4-Column Numbered Strip Inside Hero */
        .hero-pillars {{
            position: relative;
            z-index: 4;
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 14px;
            border-top: 1px solid rgba(255, 255, 255, 0.10);
            padding: 18px 0 22px;
        }}
        .pillar-item {{
            display: flex;
            align-items: center;
            gap: 9px;
            font-size: 0.84rem;
            color: #e4e4e7;
            font-weight: 500;
        }}
        .pillar-num {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.78rem;
            font-weight: 600;
            color: var(--accent);
        }}

        /* ================= SECTION HEADERS ================= */
        .section-head {{
            display: flex;
            align-items: baseline;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 12px;
            margin: 54px 0 20px;
            padding-bottom: 12px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.08);
        }}
        .section-kicker {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.14em;
            color: var(--accent);
            margin-bottom: 5px;
        }}
        .section-title {{
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 1.75rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            color: var(--text-primary);
            margin: 0;
        }}
        .section-serif {{
            font-family: 'Instrument Serif', Georgia, serif;
            font-style: italic;
            font-size: 1.15rem;
            color: var(--text-secondary);
        }}

        /* ================= EXPERIENCE TIMELINE ================= */
        .timeline {{
            position: relative;
            padding-left: 26px;
            border-left: 1px solid rgba(255, 255, 255, 0.14);
            display: flex;
            flex-direction: column;
            gap: 18px;
        }}
        .timeline-item {{
            position: relative;
            background: var(--bg-surface);
            backdrop-filter: blur(16px);
            border: 1px solid var(--border-subtle);
            border-radius: 18px;
            padding: 22px 24px;
            transition: transform 0.25s ease, border-color 0.25s ease;
        }}
        .timeline-item:hover {{
            transform: translateY(-2px);
            border-color: var(--border-accent);
        }}
        .timeline-item::before {{
            content: "";
            position: absolute;
            left: -32px;
            top: 26px;
            width: 11px;
            height: 11px;
            border-radius: 50%;
            background: var(--accent);
            border: 2px solid #07080d;
            box-shadow: 0 0 14px rgba(59, 130, 246, 0.75);
        }}
        .tl-top {{
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            flex-wrap: wrap;
            gap: 10px;
            margin-bottom: 10px;
        }}
        .tl-title {{
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 1.12rem;
            font-weight: 700;
            color: var(--text-primary);
        }}
        .tl-org {{
            font-size: 0.92rem;
            color: var(--accent-warm);
            font-weight: 500;
            margin-top: 2px;
        }}
        .tl-meta {{
            display: flex;
            align-items: center;
            gap: 8px;
            flex-wrap: wrap;
        }}
        .tl-period {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.78rem;
            color: #d4d4d8;
            background: rgba(255, 255, 255, 0.05);
            padding: 4px 10px;
            border-radius: 8px;
            border: 1px solid rgba(255, 255, 255, 0.10);
        }}
        .tl-badge {{
            font-size: 0.73rem;
            font-weight: 600;
            color: #ffffff;
            background: linear-gradient(135deg, #3b82f6, #1d4ed8);
            padding: 4px 11px;
            border-radius: 999px;
        }}
        .clean-list {{
            margin: 10px 0 14px 18px;
            padding: 0;
            color: #d4d4d8;
            font-size: 0.91rem;
            line-height: 1.6;
        }}
        .clean-list li {{
            margin-bottom: 5px;
        }}

        /* Chips */
        .chip-row {{
            display: flex;
            flex-wrap: wrap;
            gap: 7px;
        }}
        .chip {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.74rem;
            padding: 4px 10px;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.12);
            color: #e4e4e7;
        }}

        /* ================= PROJECT SHOWCASE ================= */
        .projects-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
            gap: 18px;
            margin-top: 16px;
        }}
        .project-card {{
            background: var(--bg-surface);
            backdrop-filter: blur(16px);
            border: 1px solid var(--border-subtle);
            border-radius: 20px;
            padding: 24px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            transition: transform 0.25s ease, border-color 0.25s ease, background 0.25s ease, box-shadow 0.25s ease;
        }}
        .project-card:hover {{
            transform: translateY(-4px);
            border-color: var(--border-accent);
            background: var(--bg-surface-hover);
            box-shadow: 0 22px 46px rgba(0, 0, 0, 0.55);
        }}
        .proj-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 10px;
            margin-bottom: 12px;
        }}
        .proj-metric {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.72rem;
            font-weight: 600;
            color: #dbeafe;
            background: rgba(59, 130, 246, 0.16);
            border: 1px solid rgba(59, 130, 246, 0.40);
            padding: 4px 10px;
            border-radius: 999px;
        }}
        .proj-date {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.76rem;
            color: var(--text-secondary);
        }}
        .proj-title {{
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 1.14rem;
            font-weight: 700;
            color: var(--text-primary);
            margin-bottom: 3px;
        }}
        .proj-sub {{
            font-size: 0.85rem;
            color: var(--accent-warm);
            margin-bottom: 10px;
            font-weight: 500;
        }}
        .proj-summary {{
            font-size: 0.9rem;
            color: #d4d4d8;
            line-height: 1.55;
            margin-bottom: 8px;
        }}

        /* ================= SKILLS GRID ================= */
        .skills-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(255px, 1fr));
            gap: 16px;
        }}
        .skill-card {{
            background: var(--bg-surface);
            backdrop-filter: blur(16px);
            border: 1px solid var(--border-subtle);
            border-radius: 18px;
            padding: 22px;
            transition: transform 0.22s ease, border-color 0.22s ease;
        }}
        .skill-card:hover {{
            transform: translateY(-3px);
            border-color: var(--border-accent);
        }}
        .skill-head {{
            display: flex;
            align-items: center;
            gap: 10px;
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-weight: 700;
            font-size: 0.98rem;
            color: var(--text-primary);
            margin-bottom: 14px;
        }}
        .skill-num {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.78rem;
            color: var(--accent-warm);
            background: rgba(59, 130, 246, 0.14);
            border: 1px solid rgba(59, 130, 246, 0.34);
            padding: 4px 8px;
            border-radius: 8px;
        }}

        /* ================= EDUCATION & CERTS ================= */
        .edu-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
            gap: 18px;
        }}
        .panel-card {{
            background: var(--bg-surface);
            backdrop-filter: blur(16px);
            border: 1px solid var(--border-subtle);
            border-radius: 18px;
            padding: 24px;
        }}
        .panel-title {{
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 1.06rem;
            font-weight: 700;
            color: var(--accent-warm);
            margin-bottom: 14px;
        }}
        .edu-row {{
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            gap: 12px;
            padding: 11px 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.08);
        }}
        .edu-row:last-child {{
            border-bottom: none;
            padding-bottom: 0;
        }}
        .edu-deg {{
            font-weight: 600;
            color: var(--text-primary);
            font-size: 0.93rem;
        }}
        .edu-inst {{
            font-size: 0.83rem;
            color: var(--text-secondary);
            margin-top: 2px;
        }}
        .edu-yr {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.77rem;
            color: var(--accent-warm);
            white-space: nowrap;
        }}

        /* ================= STREAMLIT NATIVE BUTTONS ================= */
        div[data-testid="stDownloadButton"] > button {{
            background: linear-gradient(135deg, #3b82f6, #1d4ed8) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 999px !important;
            font-weight: 600 !important;
            font-size: 0.88rem !important;
            padding: 0.58rem 1.25rem !important;
            width: 100%;
            box-shadow: 0 10px 26px rgba(59, 130, 246, 0.30);
            transition: transform 0.2s ease, filter 0.2s ease;
        }}
        div[data-testid="stDownloadButton"] > button:hover {{
            filter: brightness(1.08);
            transform: translateY(-1px);
        }}

        div[data-testid="stButton"] > button {{
            border-radius: 999px !important;
            font-size: 0.84rem !important;
            font-weight: 600 !important;
            padding: 0.45rem 0.9rem !important;
            width: 100%;
            transition: all 0.2s ease;
        }}
        div[data-testid="stButton"] > button[kind="primary"] {{
            background: linear-gradient(135deg, #3b82f6, #1d4ed8) !important;
            color: #ffffff !important;
            border: 1px solid #3b82f6 !important;
            box-shadow: 0 6px 20px rgba(59, 130, 246, 0.30);
        }}
        div[data-testid="stButton"] > button[kind="secondary"] {{
            background: rgba(16, 16, 22, 0.82) !important;
            color: #d4d4d8 !important;
            border: 1px solid rgba(255, 255, 255, 0.14) !important;
        }}
        div[data-testid="stButton"] > button[kind="secondary"]:hover {{
            border-color: var(--accent) !important;
            color: #ffffff !important;
        }}

        /* ================= FOOTER ================= */
        .footer-box {{
            margin-top: 56px;
            padding: 30px 24px;
            text-align: center;
            background: rgba(16, 16, 22, 0.78);
            backdrop-filter: blur(14px);
            border: 1px solid var(--border-subtle);
            border-radius: 22px;
            color: var(--text-secondary);
            font-size: 0.88rem;
        }}
        .footer-heading {{
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 1.35rem;
            font-weight: 700;
            color: var(--text-primary);
            margin-bottom: 6px;
        }}
        .footer-box a {{
            color: var(--accent-warm);
            text-decoration: none;
        }}

        @media (max-width: 1024px) {{
            .hero-body-grid {{
                grid-template-columns: 1fr;
                min-height: auto;
            }}
            .hero-portrait-layer {{
                position: relative;
                left: auto;
                top: auto;
                width: 100%;
                height: 360px;
                margin: 0 auto 14px;
                -webkit-mask-image: linear-gradient(180deg, rgba(0,0,0,1) 55%, rgba(0,0,0,0) 100%);
                mask-image: linear-gradient(180deg, rgba(0,0,0,1) 55%, rgba(0,0,0,0) 100%);
            }}
            .kpi-cluster {{
                align-items: stretch;
                justify-self: stretch;
                max-width: 100%;
            }}
            .hero-pillars {{
                grid-template-columns: repeat(2, 1fr);
            }}
        }}

        @media (max-width: 640px) {{
            .hero-stage {{
                padding: 18px 18px 0;
            }}
            .hero-pillars {{
                grid-template-columns: 1fr;
            }}
            .projects-grid {{
                grid-template-columns: 1fr;
            }}
            .kpi-row-pair {{
                grid-template-columns: 1fr;
            }}
        }}
        </style>
        """),
        unsafe_allow_html=True,
    )


def render_backdrop() -> None:
    """Render the subtle blurred ambient backdrop behind the editorial cards."""
    st.markdown(
        clean_html("""
        <div class="page-backdrop" aria-hidden="true">
          <div class="page-backdrop-img"></div>
          <div class="page-backdrop-veil"></div>
        </div>
        """),
        unsafe_allow_html=True,
    )


def render_hero(photo_uri: str | None) -> None:
    """Render the classic studio-lit hero frame inspired by the reference layout."""
    portrait_html = (
        f'<div class="hero-portrait-layer">'
        f'<img class="hero-portrait-img" src="{html.escape(photo_uri, quote=True)}" alt="Vinod G M" />'
        f'<div class="hero-portrait-rim"></div>'
        f"</div>"
        if photo_uri
        else ""
    )
    pillars_html = "".join(
        f'<div class="pillar-item"><span class="pillar-num">{html.escape(num)}</span><span>{html.escape(label)}</span></div>'
        for num, label in HERO_PILLARS
    )

    st.markdown(
        clean_html(f"""
        <section class="hero-stage">
          {portrait_html}
          <header class="hero-topbar">
            <div class="brand-mark"><span class="brand-dot"></span> {html.escape(PROFILE["name"])}</div>
            <nav class="top-nav">
              <a href="#experience">Experience</a>
              <a href="#projects">Projects</a>
              <a href="#skills">Skills</a>
              <a href="#education">Education</a>
            </nav>
            <a class="connect-pill" href="mailto:{html.escape(PROFILE['email'])}">
              <span>Let's Connect</span>
              <span class="connect-arrow">→</span>
            </a>
          </header>

          <div class="hero-body-grid">
            <div>
              <div class="hero-eyebrow">{html.escape(PROFILE["eyebrow"])}</div>
              <h1 class="hero-display">{html.escape(PROFILE["hero_line_1"])}<br>{html.escape(PROFILE["hero_line_2"])}</h1>
              <div class="hero-motto">{html.escape(PROFILE["motto_prefix"])}<span>{html.escape(PROFILE["motto_accent"])}</span></div>
              <p class="hero-bio">{html.escape(PROFILE["bio"])}</p>
              <div class="hero-links-row">
                <a class="hero-social-btn" href="{html.escape(PROFILE['github'])}" target="_blank">⌥ GitHub</a>
                <a class="hero-social-btn" href="{html.escape(PROFILE['linkedin'])}" target="_blank">in LinkedIn</a>
                <a class="hero-social-btn" href="mailto:{html.escape(PROFILE['email'])}">✉ Email</a>
              </div>
            </div>

            <div></div>

            <div class="kpi-cluster">
              <div class="kpi-glass">
                <div class="kpi-glass-top">
                  <span class="kpi-label">Bharat Electronics (BEL)</span>
                  <span class="kpi-icon">✦</span>
                </div>
                <div class="kpi-value">08/2025 – 08/2026</div>
                <div class="kpi-sub">Graduate Apprentice (Completed) • Bengaluru</div>
              </div>
              <div class="kpi-row-pair">
                <div class="kpi-glass">
                  <div class="kpi-glass-top">
                    <span class="kpi-label">Projects</span>
                    <span class="kpi-icon">↗</span>
                  </div>
                  <div class="kpi-value">8+</div>
                  <div class="kpi-sub">AI, NLP &amp; BI</div>
                </div>
                <div class="kpi-glass">
                  <div class="kpi-glass-top">
                    <span class="kpi-label">NLP Scale</span>
                    <span class="kpi-icon">★</span>
                  </div>
                  <div class="kpi-value">1M+</div>
                  <div class="kpi-sub">RoBERTa Samples</div>
                </div>
              </div>
            </div>
          </div>

          <div class="hero-pillars">{pillars_html}</div>
        </section>
        """),
        unsafe_allow_html=True,
    )

    dl_col, info_col = st.columns([1.25, 3.75], gap="medium")
    with dl_col:
        st.download_button(
            label="⬇ Download Resume",
            data=build_resume_html(),
            file_name="Vinod_GM_Resume.html",
            mime="text/html",
            help="Downloads a print-ready HTML resume (open in browser and Save as PDF anytime).",
        )
    with info_col:
        st.markdown(
            clean_html(f"""
            <div style="display:flex;align-items:center;height:100%;padding:8px 4px;color:#a1a1aa;font-size:0.86rem;flex-wrap:wrap;gap:16px;">
              <span>📍 {html.escape(PROFILE["location"])}</span>
              <span>📞 {html.escape(PROFILE["phone"])}</span>
              <span>✉ {html.escape(PROFILE["email"])}</span>
            </div>
            """),
            unsafe_allow_html=True,
        )


def render_section_header(kicker: str, title: str, subtitle: str, anchor: str) -> None:
    """Render a classic editorial section header with anchor target."""
    st.markdown(
        clean_html(f"""
        <div id="{anchor}" class="section-head">
          <div>
            <div class="section-kicker">{html.escape(kicker)}</div>
            <h2 class="section-title">{html.escape(title)}</h2>
          </div>
          <div class="section-serif">{html.escape(subtitle)}</div>
        </div>
        """),
        unsafe_allow_html=True,
    )


def render_experience() -> None:
    """Render the vertical experience timeline highlighting BEL (08/2025 – 08/2026)."""
    render_section_header(
        "Career & Training",
        "Experience Timeline",
        "Industrial analytics, modeling & reporting",
        "experience",
    )
    cards = []
    for item in EXPERIENCE:
        bullets = "".join(f"<li>{html.escape(b)}</li>" for b in item["highlights"])
        tags = "".join(f'<span class="chip">{html.escape(t)}</span>' for t in item["tags"])
        cards.append(
            f'<div class="timeline-item">'
            f'<div class="tl-top">'
            f'<div><div class="tl-title">{html.escape(item["title"])}</div>'
            f'<div class="tl-org">{html.escape(item["org"])} • {html.escape(item["location"])}</div></div>'
            f'<div class="tl-meta"><span class="tl-badge">{html.escape(item["badge"])}</span>'
            f'<span class="tl-period">{html.escape(item["period"])}</span></div>'
            f'</div>'
            f'<ul class="clean-list">{bullets}</ul>'
            f'<div class="chip-row">{tags}</div>'
            f'</div>'
        )
    st.markdown(f'<div class="timeline">{"".join(cards)}</div>', unsafe_allow_html=True)


def render_projects() -> None:
    """Render the filterable project showcase."""
    render_section_header(
        "Selected Work",
        "Project Showcase",
        "End-to-end NLP, BI & Streamlit systems",
        "projects",
    )

    if "project_filter" not in st.session_state:
        st.session_state.project_filter = "All"

    cols = st.columns(len(FILTER_CATEGORIES), gap="small")
    for idx, cat in enumerate(FILTER_CATEGORIES):
        with cols[idx]:
            is_active = st.session_state.project_filter == cat
            if st.button(
                cat,
                key=f"filter_{cat}",
                type="primary" if is_active else "secondary",
            ):
                st.session_state.project_filter = cat
                st.rerun()

    selected = st.session_state.project_filter
    visible_projects = [
        p for p in PROJECTS if selected == "All" or selected in p["categories"]
    ]

    cards_html = []
    for p in visible_projects:
        bullets = "".join(f"<li>{html.escape(b)}</li>" for b in p["bullets"])
        chips = "".join(f'<span class="chip">{html.escape(s)}</span>' for s in p["stack"])
        cards_html.append(
            f'<article class="project-card">'
            f'<div>'
            f'<div class="proj-header">'
            f'<span class="proj-metric">{html.escape(p["metric"])}</span>'
            f'<span class="proj-date">{html.escape(p["org"])} • {html.escape(p["date"])}</span>'
            f'</div>'
            f'<div class="proj-title">{html.escape(p["title"])}</div>'
            f'<div class="proj-sub">{html.escape(p["subtitle"])}</div>'
            f'<p class="proj-summary">{html.escape(p["summary"])}</p>'
            f'<ul class="clean-list">{bullets}</ul>'
            f'</div>'
            f'<div class="chip-row">{chips}</div>'
            f'</article>'
        )

    st.markdown(f'<div class="projects-grid">{"".join(cards_html)}</div>', unsafe_allow_html=True)


def render_skills() -> None:
    """Render the categorized technical and analytical skills grid."""
    render_section_header(
        "Capabilities",
        "Categorized Skills Grid",
        "Languages, BI platforms & deep learning tools",
        "skills",
    )
    cards_html = []
    for group in SKILL_GROUPS:
        chips = "".join(f'<span class="chip">{html.escape(item)}</span>' for item in group["items"])
        cards_html.append(
            f'<div class="skill-card">'
            f'<div class="skill-head"><span class="skill-num">#{html.escape(group["num"])}</span>'
            f'<span>{html.escape(group["title"])}</span></div>'
            f'<div class="chip-row">{chips}</div>'
            f'</div>'
        )
    st.markdown(f'<div class="skills-grid">{"".join(cards_html)}</div>', unsafe_allow_html=True)


def render_education_and_certs() -> None:
    """Render the Education & Certifications section."""
    render_section_header(
        "Credentials",
        "Education & Certifications",
        "Academic foundation & published work",
        "education",
    )

    edu_rows = "".join(
        f'<div class="edu-row">'
        f'<div><div class="edu-deg">{html.escape(e["degree"])}</div>'
        f'<div class="edu-inst">{html.escape(e["school"])}</div></div>'
        f'<div class="edu-yr">{html.escape(e["year"])}</div>'
        f'</div>'
        for e in EDUCATION
    )

    cert_rows = "".join(
        f'<div class="edu-row">'
        f'<div><div class="edu-deg">{html.escape(c["name"])}</div>'
        f'<div class="edu-inst">{html.escape(c["issuer"])}</div></div>'
        f'<div class="edu-yr">{html.escape(c["year"])}</div>'
        f'</div>'
        for c in CERTIFICATIONS
    )

    st.markdown(
        clean_html(f"""
        <div class="edu-grid">
          <div class="panel-card">
            <div class="panel-title">🎓 Education</div>
            {edu_rows}
          </div>
          <div class="panel-card">
            <div class="panel-title">🏅 Certifications &amp; Publications</div>
            {cert_rows}
          </div>
        </div>
        """),
        unsafe_allow_html=True,
    )


def render_footer() -> None:
    """Render classic editorial footer CTA and contact links."""
    st.markdown(
        clean_html(f"""
        <footer id="contact" class="footer-box">
          <div class="footer-heading">Let's build data-driven solutions together.</div>
          <div>{html.escape(PROFILE["name"])} &bull; Data Science &amp; Analytics &bull; {html.escape(PROFILE["location"])}</div>
          <div style="margin-top:8px;">
            <a href="mailto:{html.escape(PROFILE['email'])}">{html.escape(PROFILE['email'])}</a> &bull;
            <a href="{html.escape(PROFILE['github'])}" target="_blank">GitHub</a> &bull;
            <a href="{html.escape(PROFILE['linkedin'])}" target="_blank">LinkedIn</a> &bull;
            <span>{html.escape(PROFILE["phone"])}</span>
          </div>
        </footer>
        """),
        unsafe_allow_html=True,
    )


def main() -> None:
    """Entry point for the classic editorial portfolio Streamlit application."""
    photo_uri = load_local_photo_data_uri()
    inject_styles(photo_uri)
    render_backdrop()
    render_hero(photo_uri)
    render_experience()
    render_projects()
    render_skills()
    render_education_and_certs()
    render_footer()


if __name__ == "__main__":
    main()
