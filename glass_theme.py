"""Shared glassmorphism styling for the KasirPro Streamlit interface."""

import streamlit as st


def inject_glass_css():
    """Apply a translucent, animated 3D glass theme across app pages."""
    dark = st.session_state.get("dark_mode", False)
    if dark:
        background = "radial-gradient(ellipse at 15% 0%, #164b46 0%, #101b20 42%, #0a1116 100%)"
        glass = "rgba(18, 35, 40, .72)"
        glass_strong = "rgba(21, 43, 47, .9)"
        text = "#ecfffb"
        muted = "#a9c5c1"
        border = "rgba(216, 255, 247, .17)"
        field = "rgba(10, 25, 30, .72)"
        highlight = "rgba(255,255,255,.18)"
    else:
        background = "radial-gradient(ellipse at 15% 0%, #d7fff4 0%, #e8f4f6 42%, #dce8f0 100%)"
        glass = "rgba(255, 255, 255, .62)"
        glass_strong = "rgba(255, 255, 255, .82)"
        text = "#102b2b"
        muted = "#557271"
        border = "rgba(255, 255, 255, .72)"
        field = "rgba(255, 255, 255, .72)"
        highlight = "rgba(255,255,255,.78)"

    st.markdown(
        f"""
        <style>
        :root {{
          --glass-bg: {glass};
          --glass-strong: {glass_strong};
          --glass-text: {text};
          --glass-muted: {muted};
          --glass-border: {border};
          --glass-field: {field};
          --glass-teal: #2af3c6;
          --glass-teal-dark: #10b99c;
          --glass-highlight: {highlight};
          --glass-spring: cubic-bezier(.2,.8,.2,1);
        }}
        .stApp {{
          position: relative;
          isolation: isolate;
          background: {background} fixed !important;
          color: var(--glass-text) !important;
          font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif !important;
        }}
        /* Floating light fields create a slow, dimensional background motion. */
        .stApp::before {{
          content: "";
          position: fixed;
          inset: -35%;
          z-index: -1;
          pointer-events: none;
          background:
            radial-gradient(ellipse at 20% 30%, rgba(42,243,198,.16), transparent 34%),
            radial-gradient(ellipse at 78% 24%, rgba(71,164,255,.13), transparent 31%),
            radial-gradient(ellipse at 64% 82%, rgba(146,105,255,.12), transparent 34%);
          background-size: 130% 130%;
          animation: glass-ambient-drift 20s ease-in-out infinite alternate;
          transform: translate3d(0,0,0);
        }}
        @keyframes glass-ambient-drift {{
          0% {{ transform: translate3d(-2%, -1%, 0) rotate(-2deg) scale(1); }}
          50% {{ transform: translate3d(2%, 1%, 0) rotate(1deg) scale(1.04); }}
          100% {{ transform: translate3d(-1%, 2%, 0) rotate(2deg) scale(1.08); }}
        }}
        [data-testid="stHeader"] {{ background: transparent !important; }}
        [data-testid="stSidebar"] {{
          position: relative;
          overflow: hidden;
          background: var(--glass-bg) !important;
          backdrop-filter: blur(26px) saturate(170%);
          -webkit-backdrop-filter: blur(26px) saturate(170%);
          border-right: 1px solid var(--glass-border) !important;
          box-shadow: 16px 0 48px rgba(11, 42, 49, .18), inset -1px 0 0 var(--glass-highlight) !important;
          transform: perspective(1200px) translateZ(0);
        }}
        [data-testid="stSidebar"]::before {{
          content: "";
          position: absolute;
          inset: -20% -60%;
          z-index: 0;
          pointer-events: none;
          background: linear-gradient(115deg, transparent 38%, rgba(255,255,255,.10) 48%, rgba(42,243,198,.08) 52%, transparent 62%);
          transform: translateX(-45%) rotate(8deg);
          animation: glass-sidebar-shine 12s ease-in-out infinite;
        }}
        @keyframes glass-sidebar-shine {{
          0%, 20% {{ transform: translateX(-48%) rotate(8deg); opacity: .25; }}
          65%, 100% {{ transform: translateX(48%) rotate(8deg); opacity: .8; }}
        }}
        [data-testid="stSidebar"] > div {{ background: transparent !important; position: relative; z-index: 1; }}
        h1,h2,h3,h4,h5,h6 {{ color: var(--glass-text) !important; }}
        p,label,[data-testid="stCaptionContainer"], [data-testid="stMarkdownContainer"] {{ color: var(--glass-muted); }}
        .login-card, .product-card, .stat-card, .cart-panel, .empty-state,
        [data-testid="stMetric"], [data-testid="stDataFrame"],
        [data-testid="stForm"], [data-testid="stExpander"] {{
          background: var(--glass-bg) !important;
          border: 1px solid var(--glass-border) !important;
          backdrop-filter: blur(22px) saturate(160%);
          -webkit-backdrop-filter: blur(22px) saturate(160%);
          box-shadow: inset 0 1px 0 var(--glass-highlight), 0 16px 42px rgba(12, 47, 51, .10) !important;
          color: var(--glass-text) !important;
        }}
        .login-card {{ border-radius: 24px !important; }}
        .product-card, .stat-card, .cart-panel, .empty-state {{ border-radius: 20px !important; }}
        .login-hero {{
          background: linear-gradient(130deg, rgba(13, 61, 64, .88), rgba(13, 118, 104, .78), rgba(42, 243, 198, .58)) !important;
          border: 1px solid rgba(255,255,255,.32);
          box-shadow: inset 0 1px 0 rgba(255,255,255,.30), 0 20px 50px rgba(14, 76, 77, .22);
          backdrop-filter: blur(22px) saturate(160%);
        }}
        .cinema {{
          border: 1px solid var(--glass-border) !important;
          box-shadow: inset 0 1px 0 var(--glass-highlight), 0 20px 50px rgba(12,47,51,.18) !important;
        }}
        [data-testid="stSidebar"] [role="radiogroup"] {{
          gap: 8px !important;
          padding: 9px !important;
          border: 1px solid var(--glass-border) !important;
          border-radius: 24px !important;
          background: var(--glass-bg) !important;
          backdrop-filter: blur(22px) saturate(160%);
          -webkit-backdrop-filter: blur(22px) saturate(160%);
          box-shadow: inset 0 1px 0 var(--glass-highlight), 0 16px 34px rgba(12,47,51,.16) !important;
          transform: perspective(900px) rotateY(-2deg);
          transform-origin: left center;
        }}
        [data-testid="stSidebar"] [role="radiogroup"] label {{
          min-height: 46px;
          padding: 9px 14px !important;
          border: 1px solid transparent;
          border-radius: 16px !important;
          color: var(--glass-muted) !important;
          transform: perspective(700px) translateZ(0);
          transition: transform 360ms var(--glass-spring), background 240ms ease, box-shadow 240ms ease, color 240ms ease !important;
        }}
        [data-testid="stSidebar"] [role="radiogroup"] label:hover {{
          transform: perspective(700px) translate3d(5px,-2px,16px) rotateY(-2deg);
          background: rgba(42,243,198,.12) !important;
          color: var(--glass-text) !important;
          box-shadow: 0 10px 22px rgba(4,30,35,.18), inset 0 1px 0 var(--glass-highlight);
        }}
        [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {{
          background: var(--glass-strong) !important;
          border-color: var(--glass-border) !important;
          color: var(--glass-text) !important;
          box-shadow: inset 0 1px 0 var(--glass-highlight), 0 10px 26px rgba(42,243,198,.20) !important;
          transform: perspective(700px) translate3d(4px,0,12px) rotateY(-2deg);
        }}
        [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) [data-testid="stMarkdownContainer"] {{
          color: var(--glass-text) !important;
          font-weight: 750;
        }}
        .stButton > button, [data-testid="stDownloadButton"] button {{
          min-height: 42px;
          border-radius: 16px !important;
          border: 1px solid var(--glass-border) !important;
          background: var(--glass-bg) !important;
          color: var(--glass-text) !important;
          box-shadow: 0 6px 0 rgba(6,42,45,.12), inset 0 1px 0 var(--glass-highlight), 0 12px 26px rgba(12,47,51,.10);
          backdrop-filter: blur(16px) saturate(160%);
          -webkit-backdrop-filter: blur(16px) saturate(160%);
          font-weight: 700 !important;
          transform: perspective(600px) translateY(0) rotateX(0);
          transition: transform 240ms var(--glass-spring), background 220ms ease, box-shadow 220ms ease, border-color 220ms ease !important;
        }}
        .stButton > button:hover, [data-testid="stDownloadButton"] button:hover {{
          transform: perspective(600px) translateY(-4px) rotateX(4deg) scale(1.015);
          border-color: rgba(42,243,198,.70) !important;
          box-shadow: 0 10px 0 rgba(6,42,45,.10), inset 0 1px 0 var(--glass-highlight), 0 0 26px rgba(42,243,198,.24) !important;
        }}
        .stButton > button:active, [data-testid="stDownloadButton"] button:active {{
          transform: perspective(600px) translateY(2px) rotateX(-2deg) scale(.99);
          box-shadow: 0 2px 0 rgba(6,42,45,.12), inset 0 2px 8px rgba(6,42,45,.12) !important;
        }}
        .stButton > button[kind="primary"] {{
          background: linear-gradient(135deg, #51f8d3, #16cfb0) !important;
          border-color: rgba(42,243,198,.8) !important;
          color: #062b2b !important;
          box-shadow: 0 7px 0 rgba(4,114,99,.28), 0 0 24px rgba(42,243,198,.38), inset 0 1px 0 rgba(255,255,255,.65) !important;
        }}
        .stTextInput input, .stNumberInput input, textarea,
        [data-baseweb="select"] > div {{
          background: var(--glass-field) !important;
          color: var(--glass-text) !important;
          border-color: var(--glass-border) !important;
          border-radius: 14px !important;
          backdrop-filter: blur(14px);
        }}
        [data-baseweb="tab-list"] {{
          gap: 7px !important;
          border: 1px solid var(--glass-border) !important;
          border-radius: 999px !important;
          padding: 6px !important;
          background: var(--glass-bg) !important;
          backdrop-filter: blur(22px) saturate(160%);
        }}
        [data-baseweb="tab"] {{
          border-radius: 999px !important;
          color: var(--glass-muted) !important;
          transition: all 420ms var(--glass-spring) !important;
        }}
        [data-baseweb="tab"][aria-selected="true"] {{
          background: var(--glass-strong) !important;
          color: var(--glass-text) !important;
          box-shadow: inset 0 1px 0 var(--glass-highlight), 0 0 22px rgba(42,243,198,.22);
        }}
        [data-testid="stAlert"] {{
          background: var(--glass-bg) !important;
          border: 1px solid var(--glass-border) !important;
          border-radius: 16px !important;
          backdrop-filter: blur(18px);
        }}
        [data-testid="stDataFrame"] {{ overflow: hidden; border-radius: 18px !important; }}
        [data-testid="stMetricLabel"], [data-testid="stMetricValue"] {{ color: var(--glass-text) !important; }}
        .product-price, .cart-total, .stat-value {{ color: #10b99c !important; }}
        .brand-mark {{
          background: rgba(42,243,198,.16) !important;
          border: 1px solid rgba(42,243,198,.26);
          box-shadow: 0 0 22px rgba(42,243,198,.16);
          transform: perspective(500px) rotateY(-8deg) rotateX(5deg);
          transition: transform 350ms var(--glass-spring), box-shadow 350ms ease;
        }}
        .brand-mark:hover {{ transform: perspective(500px) rotateY(8deg) rotateX(-4deg) translateZ(8px); }}
        @media (max-width: 700px) {{
          .block-container {{ padding-top: 1.5rem !important; }}
          .login-card {{ padding: 20px !important; }}
          [data-testid="stSidebar"] [role="radiogroup"] label {{ min-height: 42px; }}
          [data-testid="stSidebar"] [role="radiogroup"] {{ transform: none; }}
        }}
        @media (prefers-reduced-motion: reduce) {{
          *, *::before, *::after {{ animation-duration: .01ms !important; transition-duration: .01ms !important; scroll-behavior: auto !important; }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
