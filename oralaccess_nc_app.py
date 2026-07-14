# ==============================================================================
# OralAccess NC  -  Dental Public Health Advocacy (single-file Streamlit app)
# ------------------------------------------------------------------------------
# A clean, editorial multi-page website with a TOP navigation bar (no sidebar).
#
#   Pages:  Home  •  Data  •  Reach Out  •  Our Team
#
#   Run it with:   streamlit run oralaccess_nc_app.py
#
# Requirements (install once):
#   pip install streamlit
#
# No React. No backend. No database. Everything lives in this one file.
#
# How navigation works:
#   The top bar links point to ?page=home / ?page=data / ?page=reach / ?page=team.
#   We read the current page from the URL (st.query_params) and render it.
#   This gives a real top-bar nav with an "active" highlight and no sidebar.
# ==============================================================================

# ---- 1. Imports -------------------------------------------------------------
import base64                                 # embeds team photos into the page
from pathlib import Path                      # finds photo files next to this script
import streamlit as st                       # builds the web UI
import streamlit.components.v1 as components  # embeds the interactive SVG map
from urllib.parse import quote               # builds safe mailto: links


# ---- 2. Page configuration --------------------------------------------------
st.set_page_config(
    page_title="OralAccess NC",
    page_icon="🦷",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ---- 3. Team data (edit these to list your real team members) ---------------
# Each member becomes a clean card on the "Our Team" page.
TEAM = [
    {"name": "Antonio Pepe", "role": "Team Member",
     "bio": "Contributed to the OralAccess NC research and advocacy project.",
     "photo": "antonio.jpg"},
    {"name": "Aihab Agour", "role": "Team Member",
     "bio": "Contributed to the OralAccess NC research and advocacy project.",
     "photo": "aihab.jpg"},
    {"name": "Mikhail Shah", "role": "Team Member",
     "bio": "Contributed to the OralAccess NC research and advocacy project.",
     "photo": "mikhail.png"},
    {"name": "Shaheen Patel", "role": "Team Member",
     "bio": "Contributed to the OralAccess NC research and advocacy project.",
     "photo": "shaheen.jpg"},
]


# ---- 3b. Officials you can contact (edit / add your verified contacts) -------
# IMPORTANT, please read:
#   * U.S. Senators do NOT publish an email address — they only take messages
#     through a web contact form. So those entries use a "form" link (no email).
#   * NC state legislators DO have public @ncleg.gov emails. Look yours up at
#     https://www.ncleg.gov/findyourlegislators and paste the verified address
#     into the "email" field below. Only addresses you put here get used —
#     nothing is auto-filled or guessed.
#
#   How the page uses this:
#     - If an official has an "email", the Send button opens your mail app
#       pre-addressed to them (mailto).
#     - If an official only has a "form", the page shows a link to that form
#       (you paste the generated message into it).
OFFICIALS = [
    {"name": "Sen. Thom Tillis — U.S. Senate (NC)", "email": "",
     "form": "https://www.tillis.senate.gov/email-me",
     "note": "U.S. senators take messages via a web form, not email."},
    {"name": "Sen. Ted Budd — U.S. Senate (NC)", "email": "",
     "form": "https://www.budd.senate.gov/contact/",
     "note": "U.S. senators take messages via a web form, not email."},
    {"name": "My NC State Senator", "email": "",
     "form": "https://www.ncleg.gov/findyourlegislators",
     "note": "Look up your NC state senator and paste their @ncleg.gov email above."},
    {"name": "My NC State Representative", "email": "",
     "form": "https://www.ncleg.gov/findyourlegislators",
     "note": "Look up your NC state representative and paste their @ncleg.gov email above."},
]


# ---- 4. Custom CSS (clean editorial look + top nav) -------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,600;0,700;0,800;1,700&family=Barlow:wght@400;500;600;700&display=swap');

    :root {
        --navy:   #16205A;   /* headlines, footer            */
        --navy-2: #1E2C7A;
        --blue:   #2563EB;   /* primary accent & buttons     */
        --blue-d: #1D4ED8;
        --sky:    #DBEAFE;   /* light blue accents           */
        --bg:     #F8FAFE;   /* clean near-white background   */
        --ink:    #2a3142;   /* body text                    */
        --muted:  #5b6478;   /* secondary text               */
        --line:   #e7ecf6;   /* hairlines / card borders     */
        --black:  #111418;   /* thick borders & hard shadows */
    }

    /* Neo-brutalist helpers: thick black borders + hard offset shadows */

    /* Clean flat background (no confetti) */
    .stApp { background: var(--bg); }
    html, body, [class*="css"] { font-family: 'Barlow', sans-serif; color: var(--ink); }

    /* Hide Streamlit's sidebar + chrome for a clean editorial frame */
    [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"] { display: none !important; }
    header[data-testid="stHeader"] { background: transparent; height: 0; }
    .block-container { padding-top: 1.4rem; padding-bottom: 2rem; max-width: 1500px;
        padding-left: 3rem; padding-right: 3rem; }

    /* ---- Top navigation bar ---- */
    .topbar {
        display: flex; align-items: center; justify-content: space-between;
        padding: 16px 4px 18px 4px; border-bottom: 5px solid var(--black); margin-bottom: 34px;
        flex-wrap: wrap; gap: 12px;
    }
    .topbar .logo {
        font-family: 'Barlow Condensed', sans-serif; font-weight: 800; font-size: 1.9rem;
        letter-spacing: -0.5px; color: var(--navy); text-transform: uppercase; line-height: 1;
    }
    .topbar .logo .nc { color: var(--blue); }
    .nav { display: flex; align-items: center; gap: 26px; flex-wrap: wrap; }
    .navlink {
        position: relative; text-decoration: none;
        font-family: 'Barlow Condensed', sans-serif; font-weight: 700; text-transform: uppercase;
        letter-spacing: 1.5px; font-size: 1.02rem; color: var(--navy); padding-bottom: 4px;
        transition: color .15s ease;
    }
    .navlink:hover { color: var(--blue); }
    .navlink.active { color: var(--blue); }
    .navlink.active::after {
        content: ""; position: absolute; left: 0; right: 0; bottom: -2px; height: 3px;
        background: var(--blue); border-radius: 2px;
    }

    /* ---- Hero ---- */
    .hero {
        background: linear-gradient(135deg, var(--navy) 0%, var(--blue) 100%);
        color: #fff; border-radius: 4px; padding: 60px 52px;
        border: 5px solid var(--black); box-shadow: 12px 12px 0 var(--black);
    }
    .hero .kicker {
        font-family: 'Barlow Condensed', sans-serif; font-weight: 700; text-transform: uppercase;
        letter-spacing: 3px; color: var(--sky); font-size: 1rem; margin-bottom: 8px;
    }
    .hero h1 {
        font-family: 'Barlow Condensed', sans-serif; font-weight: 800; text-transform: uppercase;
        margin: 0 0 14px 0; font-size: clamp(2.6rem, 6vw, 4.4rem); line-height: 0.92; letter-spacing: -1px;
    }
    .hero h1 .it { font-style: italic; color: var(--sky); }
    .hero .sub { font-weight: 700; font-size: 1.3rem; color: #eaf1ff; margin-bottom: 10px; }
    .hero .desc { font-size: 1.05rem; line-height: 1.6; color: #d7e2ff; max-width: 720px; margin-bottom: 24px; }

    /* ---- Buttons (anchor-style) ---- */
    .btn, .btn-ghost {
        display: inline-block; text-decoration: none; border-radius: 2px;
        font-family: 'Barlow Condensed', sans-serif; font-weight: 800; text-transform: uppercase;
        letter-spacing: 1px; font-size: 1.15rem; padding: 13px 28px; margin-right: 14px;
        border: 4px solid var(--black); box-shadow: 5px 5px 0 var(--black);
        transition: transform .12s ease, box-shadow .12s ease, background .15s ease;
    }
    .btn { background: #ffffff; color: var(--navy); }
    .btn:hover { background: var(--sky); transform: translate(-2px,-2px); box-shadow: 7px 7px 0 var(--black); }
    .btn-ghost { background: var(--blue); color: #fff; }
    .btn-ghost:hover { background: var(--navy); transform: translate(-2px,-2px); box-shadow: 7px 7px 0 var(--black); }

    /* ---- Section headings ---- */
    .section-title {
        font-family: 'Barlow Condensed', sans-serif; font-weight: 800; text-transform: uppercase;
        color: var(--navy); font-size: clamp(1.8rem, 4vw, 2.5rem); letter-spacing: -0.5px; margin: 6px 0 2px 0;
    }
    .section-rule { height: 7px; width: 120px; background: var(--black); margin-bottom: 18px; }
    .lead { font-size: 1.12rem; line-height: 1.65; color: var(--ink); max-width: 820px; }

    /* ---- Clean light cards (no heavy hanging borders) ---- */
    .feature {
        background: #ffffff; border: 4px solid var(--black); border-radius: 3px; padding: 26px 26px;
        height: 100%; box-shadow: 7px 7px 0 var(--black);
        transition: box-shadow .14s ease, transform .14s ease;
    }
    .feature:hover { box-shadow: 10px 10px 0 var(--black); transform: translate(-3px,-3px); }
    .feature h4 {
        font-family: 'Barlow Condensed', sans-serif; font-weight: 800; text-transform: uppercase;
        color: var(--navy); font-size: 1.3rem; margin: 0 0 8px 0;
    }
    .feature h4 .n { color: var(--blue); margin-right: 8px; }
    .feature p { color: var(--ink); font-size: 0.98rem; line-height: 1.55; margin: 0; }

    /* ---- Link cards (Home -> explore other pages) ---- */
    .linkcard {
        display: block; text-decoration: none; background: #fff; border: 4px solid var(--black);
        border-radius: 3px; padding: 24px; height: 100%; box-shadow: 7px 7px 0 var(--black);
        transition: box-shadow .14s ease, transform .14s ease;
    }
    .linkcard:hover { box-shadow: 10px 10px 0 var(--blue); transform: translate(-3px,-3px); }
    .linkcard .t { font-family: 'Barlow Condensed', sans-serif; font-weight: 800; text-transform: uppercase;
        color: var(--navy); font-size: 1.35rem; }
    .linkcard:hover .t { color: var(--blue); }
    .linkcard .d { color: var(--muted); font-size: 0.96rem; margin-top: 4px; }
    .linkcard .go { color: var(--blue); font-weight: 700; margin-top: 12px; font-family: 'Barlow Condensed'; letter-spacing: 1px; }
    /* Kill Streamlit's default underline on our custom link/button anchors */
    .navlink, .btn, .btn-ghost, .linkcard, .linkcard *, .topbar a { text-decoration: none !important; }

    /* ---- Key fact callout ---- */
    .keyfact {
        background: var(--sky); border: 4px solid var(--black); border-left: 12px solid var(--blue);
        border-radius: 3px; padding: 18px 22px; color: var(--navy); font-weight: 700;
        font-size: 1.06rem; margin: 18px 0; max-width: 900px; box-shadow: 6px 6px 0 var(--black);
    }

    /* ---- Team member cards ---- */
    .member {
        background: #fff; border: 4px solid var(--black); border-radius: 3px; padding: 28px 22px;
        text-align: center; height: 100%; box-shadow: 7px 7px 0 var(--black);
        transition: box-shadow .14s ease, transform .14s ease;
    }
    .member:hover { box-shadow: 10px 10px 0 var(--black); transform: translate(-3px,-3px); }
    .avatar {
        width: 90px; height: 90px; border-radius: 50%; margin: 0 auto 14px;
        background: linear-gradient(135deg, var(--navy), var(--blue)); color: #fff;
        border: 3px solid var(--black);
        display: flex; align-items: center; justify-content: center;
        font-family: 'Barlow Condensed', sans-serif; font-weight: 800; font-size: 1.9rem;
    }
    .avatar-img {
        width: 90px; height: 90px; border-radius: 50%; margin: 0 auto 14px; display: block;
        object-fit: cover; border: 3px solid var(--black); box-shadow: 4px 4px 0 var(--black);
    }
    .member .mname { font-family: 'Barlow Condensed', sans-serif; font-weight: 800; color: var(--navy); font-size: 1.3rem; }
    .member .role { color: var(--blue); text-transform: uppercase; letter-spacing: 1px; font-weight: 700; font-size: 0.82rem; margin: 4px 0 12px; }
    .member .bio { color: var(--ink); font-size: 0.95rem; line-height: 1.5; }

    /* ---- Stat tiles (headline numbers) ---- */
    .stat {
        background: #fff; border: 4px solid var(--black); border-radius: 3px; padding: 20px 22px;
        height: 100%; box-shadow: 7px 7px 0 var(--black);
    }
    .stat .num { font-family: 'Barlow Condensed', sans-serif; font-weight: 800; color: var(--blue);
        font-size: 2.7rem; line-height: 1; }
    .stat .lab { color: var(--ink); font-size: 0.95rem; margin-top: 8px; font-weight: 600; line-height: 1.4; }

    /* ---- Horizontal bar chart (pure CSS, single blue measure) ---- */
    .bars { margin: 4px 0 6px; max-width: 940px; }
    .bar-row { margin: 15px 0; }
    .bar-head { display: flex; justify-content: space-between; align-items: baseline; gap: 12px;
        font-weight: 700; color: var(--navy); font-size: 0.99rem; margin-bottom: 6px; }
    .bar-head .v { font-family: 'Barlow Condensed', sans-serif; color: var(--blue); font-size: 1.15rem; }
    .bar-track { background: #fff; border: 3px solid var(--black); border-radius: 2px; height: 26px; overflow: hidden; }
    .bar-fill { background: var(--blue); height: 100%; }
    .bar-fill.alt { background: var(--navy); }

    /* ---- Model comparison table ---- */
    .data-table { border-collapse: collapse; margin: 6px 0 4px; max-width: 640px; width: 100%; }
    .data-table th, .data-table td { border: 3px solid var(--black); padding: 10px 16px; text-align: left; font-size: 1rem; }
    .data-table th { background: var(--navy); color: #fff; font-family: 'Barlow Condensed', sans-serif;
        text-transform: uppercase; letter-spacing: 0.5px; font-weight: 700; }
    .data-table td { background: #fff; color: var(--ink); }
    .data-table tr.best td { background: var(--sky); font-weight: 700; color: var(--navy); }

    /* ---- Comparison callout ---- */
    .compare { display: flex; gap: 18px; flex-wrap: wrap; }
    .compare .c { flex: 1; min-width: 240px; background: var(--sky); border: 4px solid var(--black);
        border-radius: 3px; padding: 18px 20px; box-shadow: 6px 6px 0 var(--black); }
    .compare .c .big { font-family: 'Barlow Condensed', sans-serif; font-weight: 800; color: var(--navy);
        font-size: 2rem; line-height: 1; }
    .compare .c .cap { color: var(--ink); font-weight: 600; margin-top: 6px; font-size: 0.92rem; line-height: 1.4; }

    /* ---- Source / citation note ---- */
    .sources { color: var(--muted); font-size: 0.88rem; border-top: 2px solid var(--line);
        margin-top: 24px; padding-top: 12px; max-width: 940px; }

    .stMarkdown p, .stMarkdown li { color: var(--ink); font-size: 1.03rem; }

    /* ---- Form fields (brutalist + readable) ---- */
    .stTextInput input,
    .stSelectbox div[data-baseweb="select"] > div,
    .stMultiSelect div[data-baseweb="select"] > div {
        background: #fff !important; color: var(--ink) !important;
        border: 3px solid var(--black) !important; border-radius: 2px !important;
        padding: 10px 12px !important; font-size: 1.02rem !important;
    }
    .stTextInput input::placeholder { color: #9aa3b2; }
    .stTextInput input:focus { border-color: var(--blue) !important; }
    .stTextInput label, .stSelectbox label, .stMultiSelect label { font-weight: 700; color: var(--navy); }
    /* Keep the selected value AND dropdown options dark (fixes white-on-white) */
    div[data-baseweb="select"] * { color: var(--ink) !important; }
    [data-baseweb="popover"] li { color: var(--ink) !important; background: #fff !important; }
    [data-baseweb="popover"] li:hover { background: var(--sky) !important; }
    /* Multiselect chips */
    .stMultiSelect [data-baseweb="tag"] {
        background: var(--navy) !important; color: #fff !important; border-radius: 2px !important;
    }
    .stMultiSelect [data-baseweb="tag"] span { color: #fff !important; }
    /* Alerts (info / success) match the black-frame look */
    .stAlert { border: 3px solid var(--black) !important; border-radius: 3px !important; }

    /* ---- Streamlit buttons (form submit) ---- */
    .stFormSubmitButton button {
        background: var(--blue); color: #fff; border: 4px solid var(--black); border-radius: 2px;
        padding: 0.8rem 1.6rem; box-shadow: 5px 5px 0 var(--black);
        font-family: 'Barlow Condensed', sans-serif; font-weight: 800; font-size: 1.4rem;
        text-transform: uppercase; letter-spacing: 1px; transition: transform .12s ease, box-shadow .12s ease;
    }
    .stFormSubmitButton button:hover {
        background: var(--navy); color: #fff; transform: translate(-2px,-2px); box-shadow: 7px 7px 0 var(--black);
    }

    /* ---- Footer ---- */
    .footer {
        border-top: 5px solid var(--black); margin-top: 50px; padding: 26px 4px; text-align: center;
        color: var(--muted); font-size: 0.92rem;
    }
    .footer .brand { font-family: 'Barlow Condensed', sans-serif; font-weight: 800; text-transform: uppercase;
        letter-spacing: 1px; color: var(--navy); font-size: 1.1rem; }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---- 5. Which page are we on? (read from the URL) ---------------------------
PAGES = {"home": "Home", "data": "Data", "reach": "Reach Out", "team": "Our Team"}
page = st.query_params.get("page", "home")
if page not in PAGES:
    page = "home"


# ---- 6. Top navigation bar --------------------------------------------------
def nav_link(key: str) -> str:
    """Return one top-bar link, marked 'active' if it's the current page."""
    active = "active" if key == page else ""
    return f'<a class="navlink {active}" href="?page={key}" target="_self">{PAGES[key]}</a>'

st.markdown(
    f"""
    <div class="topbar">
        <div class="logo">ORALACCESS <span class="nc">NC</span></div>
        <nav class="nav">
            {nav_link("home")}
            {nav_link("data")}
            {nav_link("reach")}
            {nav_link("team")}
        </nav>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---- 7. Small shared helpers ------------------------------------------------
def section_header(title: str):
    """A consistent section heading with a short blue underline."""
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-rule"></div>', unsafe_allow_html=True)


def photo_data_uri(filename: str):
    """If an image file with this name sits next to the app, return it as a
    base64 data: URI so it can be embedded directly in the page. Else None."""
    if not filename:
        return None
    try:
        p = Path(__file__).parent / filename
        if p.exists():
            mime = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
            b64 = base64.b64encode(p.read_bytes()).decode("ascii")
            return f"data:{mime};base64,{b64}"
    except Exception:
        pass
    return None


def build_bars(items, alt: bool = False) -> str:
    """Render a simple horizontal bar chart from (label, percent) pairs.
    One blue measure, value labelled directly on each row (no legend needed)."""
    cls = "alt" if alt else ""
    rows = ""
    for label, val in items:
        rows += (
            f'<div class="bar-row">'
            f'<div class="bar-head"><span>{label}</span><span class="v">{val}%</span></div>'
            f'<div class="bar-track"><div class="bar-fill {cls}" style="width:{val}%"></div></div>'
            f'</div>'
        )
    return f'<div class="bars">{rows}</div>'


def build_factor_bars(items) -> str:
    """Bars for multiplier values (e.g. 3.93x). Bar width is scaled to the
    largest multiplier; each row is labelled with its exact value."""
    maxv = max(v for _, v in items) or 1
    rows = ""
    for label, val in items:
        width = val / maxv * 100
        rows += (
            f'<div class="bar-row">'
            f'<div class="bar-head"><span>{label}</span><span class="v">{val:.2f}×</span></div>'
            f'<div class="bar-track"><div class="bar-fill" style="width:{width:.1f}%"></div></div>'
            f'</div>'
        )
    return f'<div class="bars">{rows}</div>'


def build_nc_map_html() -> str:
    """Return the self-contained interactive NC image-map (SVG + CSS)."""
    # North Carolina outline, pre-projected into a 1000 x 319 viewBox.
    nc_path = (
        "M388.3,3.2 L467.9,5.1 L558.9,5.7 L982.2,4.5 L995.5,50.9 L963.1,46.5 L958.6,52.2 "
        "L919.2,59.2 L913.4,65.6 L887.3,67.5 L888.6,75.7 L920.4,70.0 L924.9,75.1 L959.9,69.4 "
        "L971.4,80.2 L992.4,75.7 L1000.0,103.8 L993.0,117.1 L979.0,118.4 L949.7,147.0 "
        "L910.9,148.3 L904.5,168.0 L921.1,187.8 L934.4,191.6 L909.6,224.1 L888.6,220.2 "
        "L851.7,223.4 L826.2,230.4 L786.1,252.7 L754.3,282.0 L737.7,318.9 L713.6,310.6 "
        "L671.5,318.3 L539.8,207.5 L409.3,205.6 L411.2,192.2 L393.4,172.5 L381.3,179.5 "
        "L380.6,167.4 L237.4,161.7 L205.6,166.1 L180.8,177.0 L140.7,184.6 L81.5,186.5 "
        "L0.0,185.9 L3.2,158.5 L26.1,156.0 L35.0,136.9 L63.7,119.7 L95.5,119.0 L124.1,101.2 "
        "L154.0,94.8 L179.5,68.7 L195.4,61.1 L198.6,72.6 L244.4,50.3 L265.4,54.7 L280.1,33.1 "
        "L301.7,27.4 L306.8,0.0 L388.3,3.2 Z"
    )
    cities = [
        {"name": "Winston-Salem", "x": 473.6, "y": 56.9, "lx": 405, "ly": 120},
        {"name": "High Point",    "x": 501.4, "y": 73.7, "lx": 515, "ly": 165},
        {"name": "Greensboro",    "x": 526.2, "y": 60.1, "lx": 620, "ly": 120},
    ]
    hotspots = ""
    for c in cities:
        hotspots += f"""
          <g class="hot">
            <circle cx="{c['x']}" cy="{c['y']}" r="12" fill="transparent"/>
            <circle class="ring" cx="{c['x']}" cy="{c['y']}" r="17"/>
            <line class="leader" x1="{c['x']}" y1="{c['y']}" x2="{c['lx']}" y2="{c['ly'] - 16}"/>
            <circle class="dot" cx="{c['x']}" cy="{c['y']}" r="7"/>
            <text class="name" x="{c['lx']}" y="{c['ly']}" text-anchor="middle" font-size="20">{c['name']}</text>
            <g class="tip">
              <rect x="{c['lx'] - 72}" y="{c['ly'] + 8}" width="144" height="27" rx="8" fill="#16205A"/>
              <text x="{c['lx']}" y="{c['ly'] + 26}" text-anchor="middle" font-size="14" fill="#fff">Triad survey city</text>
            </g>
          </g>"""
    return f"""
    <!doctype html><html><head><meta charset="utf-8">
    <link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Barlow:wght@400;600&display=swap" rel="stylesheet">
    <style>
      * {{ box-sizing: border-box; }}
      body {{ margin: 0; font-family: 'Barlow', sans-serif; background: transparent; }}
      .map-card {{ background: #fff; border: 4px solid #111418; border-radius: 3px;
        padding: 22px 26px 18px 26px; box-shadow: 8px 8px 0 #111418;
        max-width: 1100px; margin: 8px auto; }}
      .map-card h3 {{ font-family: 'Barlow Condensed', sans-serif; text-transform: uppercase;
        letter-spacing: -0.5px; color: #16205A; font-size: 1.6rem; margin: 0; }}
      .map-card .hint {{ color: #5b6478; font-size: 0.95rem; margin: 2px 0 10px 0; }}
      svg {{ width: 100%; height: auto; display: block; }}
      .nc {{ fill: #EAF0FC; stroke: #16205A; stroke-width: 1.6; transition: fill .2s ease; }}
      .map-card:hover .nc {{ fill: #E1EAFB; }}
      .hot {{ cursor: pointer; }}
      .hot .ring {{ fill: #2563EB; opacity: 0; transition: opacity .18s ease; }}
      .hot:hover .ring {{ opacity: 0.22; }}
      .hot .dot {{ fill: #2563EB; stroke: #fff; stroke-width: 2;
        transition: transform .18s ease, fill .18s ease; transform-box: fill-box; transform-origin: center; }}
      .hot:hover .dot {{ fill: #16205A; transform: scale(1.7); }}
      .hot .leader {{ stroke: #9fb3e0; stroke-width: 1.6; transition: stroke .18s ease; }}
      .hot:hover .leader {{ stroke: #2563EB; stroke-width: 2.4; }}
      .hot .name {{ font-family: 'Barlow Condensed', sans-serif; font-weight: 800; fill: #16205A; transition: fill .18s ease; }}
      .hot:hover .name {{ fill: #2563EB; }}
      .hot .tip {{ opacity: 0; transition: opacity .18s ease; pointer-events: none; }}
      .hot:hover .tip {{ opacity: 1; }}
    </style></head><body>
      <div class="map-card">
        <h3>The North Carolina Triad</h3>
        <div class="hint">The local survey covered all three Triad cities. Hover to highlight each one.</div>
        <svg viewBox="0 0 1000 319" xmlns="http://www.w3.org/2000/svg" role="img"
             aria-label="Map of North Carolina highlighting Greensboro, High Point, and Winston-Salem">
          <path class="nc" d="{nc_path}"/>
          {hotspots}
        </svg>
      </div>
    </body></html>
    """


# ==============================================================================
# PAGE: HOME
# ==============================================================================
def render_home():
    st.markdown(
        """
        <div class="hero">
            <div class="kicker">A grassroots oral-health project</div>
            <h1>CARE BEFORE <span class="it">the</span> CRISIS</h1>
            <div class="sub">Dental pain should not become an emergency room crisis.</div>
            <div class="desc">
                A simple, data-driven advocacy project focused on dental-related emergency
                room visits in North Carolina — especially in Greensboro, High Point, and
                Winston-Salem.
            </div>
            <a class="btn" href="?page=reach" target="_self">Reach out to an official</a>
            <a class="btn-ghost" href="?page=data" target="_self">See the data</a>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    st.write("")

    # --- The Problem ---
    section_header("The Problem")
    st.markdown(
        """
        <p class="lead">
        Many people end up in the emergency room for dental pain simply because they
        cannot access routine dental care. When preventive visits are out of reach,
        small problems like cavities or infections grow into painful emergencies.
        Common barriers include cost of care, lack of dental insurance, transportation
        issues, dentist shortages, and limited access to preventive care.
        </p>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="keyfact">
            Emergency rooms can temporarily manage dental pain and infection, but they
            usually cannot provide definitive dental treatment.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")

    # --- Explore (link cards to the other pages) ---
    section_header("Explore")
    c1, c2, c3 = st.columns(3, gap="large")
    with c1:
        st.markdown(
            """
            <a class="linkcard" href="?page=data" target="_self">
                <div class="t">The Data</div>
                <div class="d">Barriers to care and an interactive map of the Triad.</div>
                <div class="go">View data →</div>
            </a>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            """
            <a class="linkcard" href="?page=reach" target="_self">
                <div class="t">Reach Out</div>
                <div class="d">Generate an advocacy email to a senator or local official.</div>
                <div class="go">Take action →</div>
            </a>
            """,
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            """
            <a class="linkcard" href="?page=team" target="_self">
                <div class="t">Our Team</div>
                <div class="d">Meet the people behind OralAccess NC.</div>
                <div class="go">Meet the team →</div>
            </a>
            """,
            unsafe_allow_html=True,
        )


# ==============================================================================
# PAGE: DATA
# ==============================================================================
def render_data():
    section_header("Data Snapshot")
    st.markdown(
        '<p class="lead">This project paired <b>national ER data</b> — the 2022 NHAMCS '
        'Emergency Department file (~16,025 sampled visits) — with a <b>local Triad survey</b> '
        '(88 responses) to test whether the same oral-health access barriers show up in our '
        'community. They tell the same story.</p>',
        unsafe_allow_html=True,
    )
    st.write("")

    # --- Headline stat tiles (real figures from the write-up) ---
    stats = [
        ("~1.84M", "Estimated dental-related ER visits in the U.S. in 2022 (NHAMCS)"),
        ("55.4%", "of those dental ER visits were Medicaid / CHIP patients"),
        ("61.4%", "of Triad survey respondents delayed dental care because of cost"),
        ("42.9%", "ER use or consideration in the highest access-barrier group"),
    ]
    for col, (num, lab) in zip(st.columns(4, gap="large"), stats):
        col.markdown(
            f'<div class="stat"><div class="num">{num}</div><div class="lab">{lab}</div></div>',
            unsafe_allow_html=True,
        )

    st.write("")
    st.write("")

    # --- National: dental ER visits by payer (weighted share) ---
    section_header("National: Dental ER Visits by Payer")
    st.markdown(
        '<p class="lead">Weighted share of U.S. dental-related ER visits by insurance type '
        '(2022 NHAMCS). Medicaid/CHIP patients make up the majority — the project\'s main '
        'advocacy headline.</p>',
        unsafe_allow_html=True,
    )
    payer = [
        ("Medicaid / CHIP", 55.4),
        ("Private insurance", 20.9),
        ("Medicare", 15.8),
        ("Self-pay / uninsured", 7.1),
        ("Other", 0.8),
    ]
    st.markdown(build_bars(payer), unsafe_allow_html=True)

    st.write("")

    # --- Machine learning model (national) ---
    section_header("The Machine Learning Model")
    st.markdown(
        '<p class="lead">To find <i>who</i> ends up in the ER for dental problems, we trained '
        'several machine-learning models on the national data using patient characteristics — '
        'age, triage level, sex, race/ethnicity, payer, region, and ambulance arrival — rather '
        'than the diagnosis itself. Because dental visits are rare (~1.2% of ER visits), the '
        'models were judged on AUPRC and AUROC, not plain accuracy.</p>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <table class="data-table">
          <tr><th>Model</th><th>AUPRC</th><th>AUROC</th></tr>
          <tr><td>Baseline (random)</td><td>0.013</td><td>&mdash;</td></tr>
          <tr><td>Logistic regression</td><td>0.021</td><td>0.622</td></tr>
          <tr class="best"><td>Gradient boosting &mdash; best</td><td>0.034</td><td>0.731</td></tr>
          <tr><td>Random forest</td><td>0.029</td><td>0.722</td></tr>
        </table>
        """,
        unsafe_allow_html=True,
    )
    st.caption("Higher AUPRC / AUROC = better at telling dental visits apart. Gradient boosting performed best.")

    st.write("")

    st.markdown(
        '<p class="lead">The easy-to-explain logistic-regression model estimates how much more '
        'likely a visit is to be dental for each factor. These are <b>model-estimated '
        'associations, not causes</b>. A value of <b>1.0×</b> means no change; higher means more '
        'likely — and payer/coverage shows the strongest signal.</p>',
        unsafe_allow_html=True,
    )
    factors = [
        ("Self-pay / uninsured (payer)", 3.93),
        ("Medicaid / CHIP (payer)", 2.62),
        ("Private insurance (payer)", 1.69),
        ("Race: Non-Hispanic Black", 1.39),
        ("Arrived without an ambulance", 1.29),
        ("Triage level", 1.26),
        ("Age", 1.14),
        ("Race: Non-Hispanic White", 1.08),
    ]
    st.markdown(build_factor_bars(factors), unsafe_allow_html=True)
    st.caption("Logistic-regression multipliers (odds relative to a reference group). Payer/coverage factors carry the strongest association with a dental ER visit.")

    st.write("")

    # --- Local Triad survey findings ---
    section_header("Local Triad Survey (N = 88)")
    st.markdown(
        '<p class="lead">Share of local respondents reporting each barrier or experience. '
        'The same cost and coverage barriers seen nationally appear here too.</p>',
        unsafe_allow_html=True,
    )
    local = [
        ("Delayed or skipped dental care because of cost", 61.4),
        ("Rated affordability 1–2 out of 5", 52.9),
        ("No dental insurance or unsure", 35.2),
        ("Medicaid or no health insurance", 30.7),
        ("No regular dentist or dental clinic", 29.5),
        ("Considered the ER for dental pain", 21.6),
        ("Went to the ER / urgent care for dental pain", 10.2),
    ]
    st.markdown(build_bars(local, alt=True), unsafe_allow_html=True)

    st.write("")

    # --- The clearest divide: a regular dental home ---
    section_header("The Clearest Divide: A Regular Dental Home")
    st.markdown(
        '<p class="lead">Respondents <b>without</b> a regular dentist or clinic reported far '
        'more cost-related delays and ER use than those <b>with</b> one.</p>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="compare">
            <div class="c">
                <div class="big">96.2% vs 46.8%</div>
                <div class="cap">Delayed care because of cost — without a dental home vs. with one</div>
            </div>
            <div class="c">
                <div class="big">38.5% vs 14.5%</div>
                <div class="cap">Used or considered the ER for dental pain — without vs. with a dental home</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")

    # --- Access-barrier score vs ER use ---
    section_header("More Barriers, More ER Use")
    st.markdown(
        '<p class="lead">A local access-barrier score (0–6) counts things like being on '
        'Medicaid/uninsured, having no dental coverage, and having no regular dental home. '
        'ER use or consideration climbed sharply with the score.</p>',
        unsafe_allow_html=True,
    )
    score = [
        ("Higher barriers (score 4–6)", 42.9),
        ("Middle (score 2–3)", 12.0),
        ("Lower (score 0–1)", 11.4),
    ]
    st.markdown(build_bars(score), unsafe_allow_html=True)

    st.write("")
    st.write("")

    # --- Interactive NC image-map (study-area locator) ---
    components.html(build_nc_map_html(), height=480, scrolling=False)
    st.caption("The local survey focused on the North Carolina Triad — Greensboro, High Point, and Winston-Salem.")

    st.write("")

    # --- Why the Triad ---
    section_header("Why the Triad?")
    st.markdown(
        """
        <p class="lead">
        Greensboro, High Point, and Winston-Salem — together known as the <b>Triad</b> —
        make a useful place to study oral healthcare access. The three cities sit close
        together but show <b>different socioeconomic patterns, transportation access, and
        healthcare access challenges</b>. Comparing them helps reveal how cost, insurance,
        and coverage barriers shape dental emergency room use across one region.
        </p>
        """,
        unsafe_allow_html=True,
    )

    # --- Sources / citation ---
    st.markdown(
        '<div class="sources"><b>Sources:</b> National Hospital Ambulatory Medical Care Survey '
        '(NHAMCS) 2022 Emergency Department public-use file, CDC/NCHS. Local Oral Health Access '
        'Survey, 2026 (N = 88 — an illustrative community sample, not a statistically '
        'representative one).</div>',
        unsafe_allow_html=True,
    )


# ==============================================================================
# PAGE: REACH OUT (advocacy email to a senator or local official)
# ==============================================================================
def render_reach():
    section_header("Reach Out to a Senator or Local Official")
    st.markdown(
        '<p class="lead">Fill in your details, choose who to contact, then press '
        '<b>Send email</b>. Your own email app (Gmail, Outlook, Mail…) opens with the '
        'message and the officials\' addresses already filled in — just review and hit Send.</p>',
        unsafe_allow_html=True,
    )
    st.write("")

    # --- Your details (these personalize the message) ---
    name = st.text_input("Your name", placeholder="Your full name")
    c1, c2 = st.columns(2)
    with c1:
        zip_code = st.text_input("ZIP code", placeholder="e.g. 27401")
    with c2:
        city = st.text_input("City", placeholder="e.g. Greensboro")
    concern = st.selectbox(
        "Main concern",
        ["Cost of care", "Lack of insurance", "Transportation",
         "Dentist shortages", "Emergency room overuse"],
    )

    # --- Who to send it to ---
    chosen_names = st.multiselect(
        "Send to",
        [o["name"] for o in OFFICIALS],
        default=[OFFICIALS[0]["name"], OFFICIALS[1]["name"]],
        help="U.S. senators use a web form; NC legislators use email (add their address in the file).",
    )
    extra_email = st.text_input(
        "Add another recipient email (optional)",
        placeholder="e.g. your.legislator@ncleg.gov",
        help="Paste any verified official email to include them directly.",
    )

    # --- Build the message ---
    display_name = name.strip() if name.strip() else "[Your name]"
    selected_concern = concern.lower()
    subject = "Preventable dental-related ER visits in North Carolina"
    body = f"""Dear Representative,

I am writing to bring attention to preventable dental-related emergency room visits in my community. Many residents face barriers such as {selected_concern}, cost, lack of insurance, transportation challenges, and limited access to preventive dental care.

Emergency rooms can temporarily manage dental pain, but they usually cannot provide definitive dental treatment. I urge you to support policies that improve access to affordable preventive dental care in North Carolina.

Oral health is healthcare.

Sincerely,
{display_name}"""

    # Sort selected officials into "has email" vs "form only".
    chosen = [o for o in OFFICIALS if o["name"] in chosen_names]
    recipient_emails = [o["email"] for o in chosen if o["email"]]
    if extra_email.strip():
        recipient_emails.append(extra_email.strip())
    form_only = [o for o in chosen if not o["email"] and o.get("form")]

    st.write("")

    # --- Send buttons: open a pre-filled message in Outlook (or default app) ---
    if recipient_emails:
        to = ",".join(recipient_emails)
        # Encode each address, but keep literal commas between recipients.
        to_encoded = ",".join(quote(e) for e in recipient_emails)

        # Outlook-on-the-web "compose" deep link: opens a new Outlook message
        # already addressed, with the subject and body filled in.
        outlook_url = (
            "https://outlook.office.com/mail/deeplink/compose"
            f"?to={to_encoded}&subject={quote(subject)}&body={quote(body)}"
        )
        # mailto opens whatever mail app is the system default (e.g. Outlook desktop).
        mailto = f"mailto:{to_encoded}?subject={quote(subject)}&body={quote(body)}"

        st.markdown(
            f'<a class="btn-ghost" href="{outlook_url}" target="_blank">Open in Outlook →</a>'
            f'<a class="btn" href="{mailto}">Open in default mail app</a>',
            unsafe_allow_html=True,
        )
        st.caption(
            "Opens a new message addressed to: " + to +
            " — with the subject and message already filled in. Review, then press Send. "
            "(The Outlook button opens Outlook on the web; the other opens your computer's default mail app.)"
        )
    else:
        st.info(
            "None of the officials you picked has an email address set yet. "
            "U.S. senators don't publish one (they only take a web form), so the "
            "Outlook button needs a real address. Add a verified @ncleg.gov email in "
            "the box above (or in the OFFICIALS list in the file) to enable it."
        )

    # --- Officials with no public email: a button straight to their web form ---
    if form_only:
        st.write("")
        st.markdown("**These officials use a web contact form (no public email):**")
        for o in form_only:
            st.markdown(
                f'<a class="btn" href="{o["form"]}" target="_blank">Open {o["name"]} contact form →</a>',
                unsafe_allow_html=True,
            )
            st.caption(o["note"])

    # --- Message preview (copyable, e.g. to paste into a senator's web form) ---
    st.write("")
    st.markdown("**Message preview** (copyable):")
    st.code(body, language="text")  # box has a built-in copy button


# ==============================================================================
# PAGE: OUR TEAM
# ==============================================================================
def render_team():
    section_header("Our Team")
    st.markdown(
        '<p class="lead">The people behind OralAccess NC — a student dental public health '
        'advocacy project focused on the North Carolina Triad.</p>',
        unsafe_allow_html=True,
    )
    st.write("")

    # Render one clean card per team member, in rows of up to 4 columns.
    cols = st.columns(len(TEAM), gap="large")
    for col, member in zip(cols, TEAM):
        # Use a real photo if one is available; otherwise fall back to initials.
        photo = photo_data_uri(member.get("photo", ""))
        if photo:
            avatar = f'<img class="avatar-img" src="{photo}" alt="{member["name"]}">'
        else:
            initials = "".join(word[0] for word in member["name"].split()[:2]).upper()
            avatar = f'<div class="avatar">{initials}</div>'
        with col:
            st.markdown(
                f"""
                <div class="member">
                    {avatar}
                    <div class="mname">{member['name']}</div>
                    <div class="role">{member['role']}</div>
                    <div class="bio">{member['bio']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


# ---- 8. Render the selected page --------------------------------------------
if page == "home":
    render_home()
elif page == "data":
    render_data()
elif page == "reach":
    render_reach()
elif page == "team":
    render_team()


# ---- 9. Shared footer -------------------------------------------------------
st.markdown(
    """
    <div class="footer">
        <div class="brand">OralAccess NC</div>
        Student Dental Public Health Advocacy • Oral health is healthcare • Sources: NHAMCS 2022 (CDC/NCHS) &amp; a local Triad survey (N = 88)
    </div>
    """,
    unsafe_allow_html=True,
)
