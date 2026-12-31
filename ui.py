import streamlit as st


def apply_theme():
    """Global visual system for Smart Campus."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

        :root {
            --sc-ink: #17233b;
            --sc-muted: #68758d;
            --sc-blue: #3157d5;
            --sc-cyan: #19a7b5;
            --sc-line: #e6ebf3;
            --sc-panel: #ffffff;
        }
        html, body, [class*="css"] {
            font-family: 'DM Sans', sans-serif;
            color: var(--sc-ink);
        }
        .stApp {
            background:
                radial-gradient(circle at 5% 0%, rgba(49,87,213,.09), transparent 28rem),
                radial-gradient(circle at 95% 8%, rgba(25,167,181,.08), transparent 25rem),
                #f5f7fb;
        }
        [data-testid="stHeader"] { background: rgba(245,247,251,.82); }
        [data-testid="stToolbar"] { right: 1rem; }
        .block-container { max-width: 1440px; padding-top: 2rem; padding-bottom: 3rem; }
        h1, h2, h3 { font-family: 'Manrope', sans-serif !important; color: var(--sc-ink); letter-spacing: -.035em; }
        h1 { font-weight: 800 !important; }
        h2 { font-weight: 750 !important; }
        h3 { font-weight: 700 !important; }
        p, label, .stCaption { color: var(--sc-muted); }
        .sc-hero {
            position: relative; overflow: hidden; padding: 2rem 2.2rem;
            margin: .2rem 0 1.7rem; border-radius: 24px;
            color: white; background: linear-gradient(120deg, #172b62 0%, #3157d5 58%, #19a7b5 120%);
            box-shadow: 0 18px 45px rgba(37,70,160,.18);
        }
        .sc-hero:after {
            content: ''; position: absolute; width: 260px; height: 260px; right: -55px; top: -120px;
            border: 1px solid rgba(255,255,255,.22); border-radius: 50%;
            box-shadow: 0 0 0 28px rgba(255,255,255,.045), 0 0 0 58px rgba(255,255,255,.035);
        }
        .sc-eyebrow { color: #c9e8ff; font-size: .74rem; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; }
        .sc-hero-title { color: white; font-family: 'Manrope',sans-serif; font-size: clamp(1.8rem,4vw,2.8rem); font-weight: 800; line-height: 1.12; margin: .55rem 0; }
        .sc-hero-copy { color: rgba(255,255,255,.82); font-size: 1rem; max-width: 660px; margin: 0; }
        [data-testid="stMetric"] {
            background: var(--sc-panel); border: 1px solid var(--sc-line); padding: 1.1rem 1.2rem;
            border-radius: 18px; box-shadow: 0 5px 18px rgba(28,44,82,.045);
        }
        [data-testid="stMetricLabel"] { color: var(--sc-muted); font-weight: 600; }
        [data-testid="stMetricValue"] { color: var(--sc-ink); font-family: 'Manrope',sans-serif; font-weight: 800; }
        [data-testid="stVerticalBlockBorderWrapper"] {
            border-color: var(--sc-line) !important; border-radius: 18px !important;
            box-shadow: 0 5px 18px rgba(28,44,82,.035);
        }
        div[data-testid="stForm"] {
            background: white; border: 1px solid var(--sc-line); border-radius: 18px;
            padding: 1.15rem 1.25rem; box-shadow: 0 5px 18px rgba(28,44,82,.035);
        }
        /* Force readable button labels across Streamlit themes and button variants. */
        .stButton > button, .stFormSubmitButton > button,
        [data-testid="stBaseButton-primary"], [data-testid="stBaseButton-secondary"] {
            border: 0 !important; border-radius: 11px !important; min-height: 2.7rem;
            font-weight: 700 !important; color: #ffffff !important;
            background: linear-gradient(110deg, #2446b8, #176da9) !important;
            box-shadow: 0 5px 13px rgba(36,70,184,.20);
            transition: transform .15s ease, box-shadow .15s ease;
        }
        .stButton > button *, .stFormSubmitButton > button *,
        [data-testid="stBaseButton-primary"] *, [data-testid="stBaseButton-secondary"] * {
            color: #ffffff !important; -webkit-text-fill-color: #ffffff !important;
            opacity: 1 !important; visibility: visible !important;
        }
        .stButton > button:hover, .stFormSubmitButton > button:hover,
        [data-testid="stBaseButton-primary"]:hover, [data-testid="stBaseButton-secondary"]:hover {
            color: #ffffff !important; transform: translateY(-1px);
            box-shadow: 0 8px 18px rgba(36,70,184,.26);
        }
        .stTextInput input, .stTextArea textarea, .stNumberInput input, [data-baseweb="select"] > div {
            border-radius: 10px !important; border-color: #dce3ef !important; background: #fbfcff !important;
        }
        [data-testid="stTabs"] [data-baseweb="tab-list"] {
            gap: .45rem; background: #edf1f8; padding: .38rem; border-radius: 13px;
        }
        [data-testid="stTabs"] button[role="tab"] {
            border-radius: 9px; padding: .55rem 1rem; font-weight: 650;
        }
        [data-testid="stTabs"] button[aria-selected="true"] {
            background: white; box-shadow: 0 2px 8px rgba(28,44,82,.08);
        }
        [data-testid="stDataFrame"], [data-testid="stTable"] {
            border: 1px solid var(--sc-line); border-radius: 14px; overflow: hidden;
        }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #17264d 0%, #1d376e 100%);
        }
        [data-testid="stSidebar"] * { color: #eef4ff; }
        [data-testid="stSidebar"] [data-testid="stMetric"] { background: rgba(255,255,255,.09); }
        hr { border-color: var(--sc-line); }
        @media (max-width: 700px) {
            .block-container { padding: 1rem 1rem 2rem; }
            .sc-hero { padding: 1.5rem; border-radius: 18px; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_header():
    st.markdown(
        """
        <section class="sc-hero">
          <div class="sc-eyebrow">Connected campus · Smarter decisions</div>
          <div class="sc-hero-title">Smart Campus<br>Analytics &amp; Management</div>
          <p class="sc-hero-copy">One connected platform for students, faculty and administrators.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )
