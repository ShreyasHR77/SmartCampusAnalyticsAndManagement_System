import streamlit as st


def apply_theme():
    """Clean, polished visual system for Smart Campus."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

        :root {
            --ink: #17243b;
            --muted: #718096;
            --blue: #3157d5;
            --line: #e8edf4;
            --surface: #ffffff;
        }
        html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
        .stApp {
            background:
                radial-gradient(ellipse at 8% 0%, rgba(49,87,213,.055), transparent 34rem),
                #f6f8fc;
            color: var(--ink);
        }
        [data-testid="stHeader"] { background: rgba(246,248,252,.88); }
        [data-testid="stToolbar"] { right: 1rem; }
        #MainMenu, footer { visibility: hidden; }
        .block-container { max-width: 1380px; padding-top: 1.7rem; padding-bottom: 3.5rem; }
        h1, h2, h3, h4 {
            font-family: 'Manrope', sans-serif !important;
            color: var(--ink) !important;
            letter-spacing: -.035em;
        }
        h1 { font-weight: 800 !important; }
        h2 { font-weight: 750 !important; }
        h3 { font-weight: 700 !important; }
        p, label, .stCaption { color: var(--muted); }
        .sc-hero {
            position: relative; overflow: hidden;
            padding: 2rem 2.25rem; margin: .2rem 0 1.8rem;
            border: 1px solid rgba(255,255,255,.12); border-radius: 22px;
            color: #fff;
            background: linear-gradient(112deg, #14254c 0%, #24458f 58%, #287e91 115%);
            box-shadow: 0 16px 38px rgba(24,48,98,.13);
        }
        .sc-hero:after {
            content: ''; position: absolute; width: 270px; height: 270px;
            right: -70px; top: -145px; border: 1px solid rgba(255,255,255,.2);
            border-radius: 50%; box-shadow: 0 0 0 30px rgba(255,255,255,.035), 0 0 0 62px rgba(255,255,255,.025);
        }
        .sc-eyebrow { color: #c8e4f3; font-size: .7rem; font-weight: 700; letter-spacing: .17em; text-transform: uppercase; }
        .sc-hero-title { color: #fff !important; font-family: 'Manrope',sans-serif; font-size: clamp(1.85rem,4vw,2.65rem); font-weight: 800; line-height: 1.12; letter-spacing: -.045em; margin: .55rem 0; }
        .sc-hero-copy { color: rgba(255,255,255,.78) !important; font-size: .98rem; max-width: 650px; margin: 0; }
        [data-testid="stMetric"] {
            background: var(--surface); border: 1px solid var(--line);
            padding: 1rem 1.15rem; border-radius: 16px;
            box-shadow: 0 4px 15px rgba(25,43,76,.035);
        }
        [data-testid="stMetricLabel"] { color: var(--muted) !important; font-weight: 600; }
        [data-testid="stMetricValue"] { color: var(--ink) !important; font-family: 'Manrope',sans-serif; font-weight: 800; }
        [data-testid="stVerticalBlockBorderWrapper"] {
            border-color: var(--line) !important; border-radius: 16px !important;
            box-shadow: 0 4px 14px rgba(25,43,76,.025);
        }
        div[data-testid="stForm"] {
            background: #fff; border: 1px solid var(--line);
            border-radius: 16px; padding: 1.2rem 1.3rem;
            box-shadow: 0 4px 14px rgba(25,43,76,.025);
        }
        .stButton > button, .stFormSubmitButton > button,
        [data-testid="stBaseButton-primary"], [data-testid="stBaseButton-secondary"] {
            border: 0 !important; border-radius: 10px !important;
            min-height: 2.65rem; padding: .55rem 1.05rem;
            font-weight: 700 !important; color: #fff !important;
            background: linear-gradient(110deg, #2446b8, #176da9) !important;
            box-shadow: 0 4px 11px rgba(36,70,184,.16);
            transition: transform .15s ease, box-shadow .15s ease;
        }
        .stButton > button *, .stFormSubmitButton > button *,
        [data-testid="stBaseButton-primary"] *, [data-testid="stBaseButton-secondary"] * {
            color: #fff !important; -webkit-text-fill-color: #fff !important;
            opacity: 1 !important; visibility: visible !important;
        }
        .stButton > button:hover, .stFormSubmitButton > button:hover,
        [data-testid="stBaseButton-primary"]:hover, [data-testid="stBaseButton-secondary"]:hover {
            color: #fff !important; transform: translateY(-1px);
            box-shadow: 0 7px 16px rgba(36,70,184,.22);
        }
        .stTextInput input, .stTextArea textarea, .stNumberInput input,
        [data-baseweb="select"] > div, [data-testid="stDateInput"] input {
            border-radius: 9px !important; border-color: #dce4ef !important;
            background: #fbfcfe !important;
        }
        [data-testid="stTabs"] [data-baseweb="tab-list"] {
            gap: .35rem; background: #edf1f7; padding: .35rem;
            border: 1px solid #e6ebf3; border-radius: 12px;
        }
        [data-testid="stTabs"] button[role="tab"] {
            border-radius: 8px; padding: .52rem .85rem;
            font-weight: 650; color: #5f6d83;
        }
        [data-testid="stTabs"] button[aria-selected="true"] {
            background: #fff; color: #203b79;
            box-shadow: 0 2px 7px rgba(28,44,82,.07);
        }
        [data-testid="stDataFrame"], [data-testid="stTable"] {
            border: 1px solid var(--line); border-radius: 12px; overflow: hidden;
        }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #14254c 0%, #1c376c 100%);
        }
        [data-testid="stSidebar"] * { color: #edf3ff; }
        [data-testid="stSidebar"] [data-testid="stMetric"] { background: rgba(255,255,255,.08); }
        [data-testid="stAlert"] { border-radius: 11px; }
        hr { border-color: var(--line); }
        @media (max-width: 700px) {
            .block-container { padding: 1rem 1rem 2rem; }
            .sc-hero { padding: 1.45rem; border-radius: 17px; }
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
          <p class="sc-hero-copy">A clear, connected view of campus life for students, faculty and administrators.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )
