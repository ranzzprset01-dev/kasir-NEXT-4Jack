import hashlib

import psycopg2
import streamlit as st

import menu
from glass_theme import inject_glass_css

# ---------------------------------------------------------
# KONFIGURASI HALAMAN
# ---------------------------------------------------------
st.set_page_config(
    page_title="KasirPro - Aplikasi Kasir Modern",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------
# FUNGSI KONEKSI SUPABASE POSTGRESQL
# ---------------------------------------------------------
def get_db_connection():
    try:
        if "DATABASE_URL" in st.secrets:
            return psycopg2.connect(st.secrets["DATABASE_URL"])
        return psycopg2.connect(
            host=st.secrets.get("DB_HOST"),
            dbname=st.secrets.get("DB_NAME", "postgres"),
            user=st.secrets.get("DB_USER", "postgres"),
            password=st.secrets.get("DB_PASSWORD"),
            port=st.secrets.get("DB_PORT", 5432),
            sslmode="require",
        )
    except Exception as exc:
        st.error(f"Gagal terhubung ke database Supabase: {exc}")
        st.info("Pastikan DATABASE_URL atau konfigurasi DB_* tersedia di Streamlit Secrets.")
        return None


# ---------------------------------------------------------
# FUNGSI KEAMANAN (HASH PASSWORD)
# ---------------------------------------------------------
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def inject_login_css():
    dark_mode = st.session_state.get("dark_mode", True)

    if dark_mode:
        app_background = "radial-gradient(ellipse at 15% 0%, #164b46 0%, #101b20 42%, #0a1116 100%)"
        card_background = "rgba(18,35,40,.72)"
        field_background = "rgba(10,25,30,.72)"
        text_color = "#ecfffb"
        muted_color = "#a9c5c1"
        border_color = "rgba(216,255,247,.17)"
    else:
        app_background = "radial-gradient(ellipse at 15% 0%, #d7fff4 0%, #e8f4f6 42%, #dce8f0 100%)"
        card_background = "rgba(255,255,255,.62)"
        field_background = "rgba(255,255,255,.72)"
        text_color = "#102b2b"
        muted_color = "#557271"
        border_color = "rgba(255,255,255,.72)"

    st.markdown(
        f"""
        <style>
        :root {{
            --login-bg:{app_background};
            --login-card:{card_background};
            --login-field:{field_background};
            --login-text:{text_color};
            --login-muted:{muted_color};
            --login-border:{border_color};
        }}
        .stApp {{
            background:{app_background} fixed !important;
            color:{text_color} !important;
            font-family:Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif !important;
        }}
        [data-testid="stHeader"] {{ background:transparent !important; }}
        [data-testid="stSidebar"] {{
            background:{card_background} !important;
            backdrop-filter:blur(22px) saturate(160%);
            border-right:1px solid {border_color} !important;
        }}
        .block-container {{ max-width:1180px; width:calc(100% - 2rem); padding:clamp(1.25rem,4vh,3rem) 0 2.5rem; }}
        h1,h2,h3,h4 {{ color:{text_color} !important; letter-spacing:-.03em; }}
        p,label,[data-testid="stCaptionContainer"] {{ color:{muted_color} !important; }}

        .login-layout {{
            width:min(100%,520px);
            margin:clamp(1rem,5vh,3rem) auto 2rem;
        }}
        .login-hero {{
            position:relative; isolation:isolate; overflow:hidden;
            padding:clamp(23px,5vw,34px); margin-bottom:18px;
            border:1px solid rgba(255,255,255,.32); border-radius:24px;
            color:#fff;
            background:linear-gradient(135deg,rgba(13,61,64,.92),rgba(13,118,104,.82),rgba(42,243,198,.56));
            box-shadow:inset 0 1px 0 rgba(255,255,255,.30),0 20px 50px rgba(14,76,77,.22);
            backdrop-filter:blur(22px) saturate(160%);
            animation:login-fade-up .6s ease both;
        }}
        .login-hero::after {{
            content:""; position:absolute; z-index:-1;
            width:220px; height:220px; right:-80px; top:-120px; border-radius:50%;
            background:radial-gradient(circle,rgba(255,255,255,.28),transparent 70%);
        }}
        .login-mark {{
            display:inline-grid; width:54px; height:54px; place-items:center;
            margin-bottom:13px; border:1px solid rgba(255,255,255,.30);
            border-radius:17px; background:rgba(255,255,255,.15);
            box-shadow:0 8px 24px rgba(5,45,43,.16); font-size:28px;
        }}
        .login-hero h2 {{ color:#fff !important; margin:0 0 8px; font-size:clamp(27px,5vw,34px); }}
        .login-hero p {{ color:rgba(255,255,255,.86) !important; max-width:42ch; margin:0; font-size:14px; line-height:1.65; }}

        [data-baseweb="tab-list"] {{
            width:100%; box-sizing:border-box; gap:7px !important; padding:6px !important;
            border:1px solid {border_color} !important; border-radius:999px !important;
            background:{card_background} !important; backdrop-filter:blur(22px) saturate(160%);
        }}
        [data-baseweb="tab"] {{ flex:1; justify-content:center; border-radius:999px !important; color:{muted_color} !important; }}
        [data-baseweb="tab"][aria-selected="true"] {{ background:rgba(42,243,198,.16) !important; color:{text_color} !important; }}
        [data-baseweb="tab-panel"] {{ padding:clamp(16px,4vw,25px) 2px 0; }}
        [data-baseweb="tab-panel"] h3 {{ font-size:clamp(21px,4vw,26px); line-height:1.25; letter-spacing:-.035em; }}

        .stTextInput [data-baseweb="input"] > div {{
            min-height:46px; border-radius:12px;
            background:{field_background} !important; border-color:{border_color} !important;
        }}
        .stTextInput input {{ color:{text_color} !important; }}
        .stTextInput input::placeholder {{ color:{muted_color} !important; opacity:.9; }}

        .stButton > button,[data-testid="stDownloadButton"] button {{
            min-height:46px; border-radius:999px !important;
            border:1px solid {border_color} !important; background:{card_background} !important;
            color:{text_color} !important; font-weight:750;
            box-shadow:inset 0 1px 0 rgba(255,255,255,.18);
            backdrop-filter:blur(16px) saturate(160%);
            transition:transform .35s cubic-bezier(.34,1.56,.64,1),box-shadow .22s ease !important;
        }}
        .stButton > button:hover,[data-testid="stDownloadButton"] button:hover {{
            transform:translateY(-2px) scale(1.015);
            border-color:rgba(42,243,198,.65) !important;
            box-shadow:0 0 22px rgba(42,243,198,.22);
        }}
        .stButton > button[kind="primary"] {{
            background:#2af3c6 !important; border-color:#2af3c6 !important;
            color:#062b2b !important; box-shadow:0 0 22px rgba(42,243,198,.50) !important;
        }}
        [data-testid="stAlert"] {{ background:{card_background} !important; border:1px solid {border_color} !important; border-radius:16px; }}

        .quick-actions-wrap [data-testid="stHorizontalBlock"] {{
            display:grid !important; grid-template-columns:repeat(4,minmax(0,1fr));
            gap:clamp(10px,2vw,24px); align-items:stretch;
        }}
        .quick-actions-wrap [data-testid="column"] {{ width:100% !important; min-width:0 !important; }}
        .quick-actions-wrap .stButton {{ height:100%; }}
        .quick-actions-wrap .stButton > button {{
            width:100%; min-height:130px; height:100%; padding:16px 10px;
            display:flex; flex-direction:column; justify-content:center; align-items:center; gap:9px;
            border:1px solid rgba(255,255,255,.18) !important; border-radius:14px !important;
            color:#fff !important; font-size:16px; font-weight:700;
            background:linear-gradient(145deg,#022c43,#053f5e) !important;
            box-shadow:0 10px 25px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.12) !important;
            transform-style:preserve-3d;
            transition:transform .4s cubic-bezier(.18,.9,.32,1),box-shadow .3s,filter .3s !important;
        }}
        .quick-actions-wrap [data-testid="column"]:nth-child(2) .stButton > button {{ background:linear-gradient(145deg,#24104f,#3a0ca3) !important; }}
        .quick-actions-wrap [data-testid="column"]:nth-child(3) .stButton > button {{ background:linear-gradient(145deg,#5a3d00,#f59e0b) !important; }}
        .quick-actions-wrap [data-testid="column"]:nth-child(4) .stButton > button {{ background:linear-gradient(145deg,#004d40,#10b981) !important; }}
        .quick-actions-wrap .stButton > button:hover {{ transform:rotateX(8deg) rotateY(-6deg) translateY(-5px) !important; filter:brightness(1.12); }}
        .quick-actions-wrap [data-testid="column"]:nth-child(2) .stButton > button:hover {{ box-shadow:0 16px 30px rgba(0,0,0,.45),0 0 18px rgba(124,58,237,.35) !important; }}
        .quick-actions-wrap [data-testid="column"]:nth-child(3) .stButton > button:hover {{ box-shadow:0 16px 30px rgba(0,0,0,.45),0 0 18px rgba(245,158,11,.35) !important; }}
        .quick-actions-wrap [data-testid="column"]:nth-child(4) .stButton > button:hover {{ box-shadow:0 16px 30px rgba(0,0,0,.45),0 0 18px rgba(16,185,129,.35) !important; }}
        .quick-actions-wrap .stButton > button:active {{ transform:translateY(2px) scale(.97) !important; }}

        @keyframes login-fade-up {{ from{{opacity:0;transform:translateY(12px)}} to{{opacity:1;transform:translateY(0)}} }}
        @media(max-width:760px) {{
            .quick-actions-wrap [data-testid="stHorizontalBlock"] {{ grid-template-columns:repeat(2,minmax(0,1fr)); }}
            .quick-actions-wrap .stButton > button {{ min-height:112px; }}
        }}
        @media(max-width:600px) {{
            .block-container {{ width:calc(100% - 1.25rem); padding-top:1rem; }}
            .login-layout {{ margin:1rem auto 1.5rem; }}
            .login-hero {{ border-radius:20px; }}
        }}
        @media(max-width:360px) {{
            .quick-actions-wrap [data-testid="stHorizontalBlock"] {{ grid-template-columns:1fr; }}
            .quick-actions-wrap .stButton > button {{ min-height:88px; }}
        }}
        @media(prefers-reduced-motion:reduce) {{
            *,*::before,*::after {{ animation-duration:.01ms!important; animation-iteration-count:1!important; transition-duration:.01ms!important; }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_quick_actions():
    st.markdown('<div class="quick-actions-wrap">', unsafe_allow_html=True)
    st.markdown("#### Akses cepat")
    columns = st.columns(4, gap="small")
    actions = (
        ("▶️", "Start", "Kasir / Produk"),
        ("⭐", "Favorite", "Dashboard"),
        ("✓", "Confirm", "Riwayat transaksi"),
        ("⚙️", "Settings", None),
    )
    for column, (icon, label, destination) in zip(columns, actions):
        with column:
            if st.button(f"{icon}\n{label}", key=f"login_quick_action_{label.lower()}", use_container_width=True):
                if destination:
                    st.session_state["kasir_navigation"] = destination
                else:
                    st.session_state["dark_mode"] = not st.session_state.get("dark_mode", True)
                st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)


# ---------------------------------------------------------
# INITIALISASI SESSION STATE
# ---------------------------------------------------------
for key, default in (("logged_in", False), ("user_id", None), ("nama", None), ("username", None), ("dark_mode", True)):
    if key not in st.session_state:
        st.session_state[key] = default

with st.sidebar:
    st.markdown("### 🎨 Tampilan")
    dark_mode = st.session_state["dark_mode"]
    toggle_text = "☀️  Ganti ke mode terang" if dark_mode else "🌙  Ganti ke mode gelap"
    if st.button(toggle_text, key="theme_toggle", use_container_width=True):
        st.session_state["dark_mode"] = not dark_mode
        st.rerun()
    st.markdown(
        f'<div style="font-size:12px;color:#a1a1aa;padding:0 4px 8px">'
        f'{"Mode gelap aktif" if dark_mode else "Mode terang aktif"}</div>',
        unsafe_allow_html=True,
    )

inject_login_css()
inject_glass_css()

# ---------------------------------------------------------
# ALUR NAVIGASI UTAMA
# ---------------------------------------------------------
if st.session_state["logged_in"]:
    menu.render_app(get_db_connection)
    inject_glass_css()
    render_quick_actions()
else:
    st.markdown('<main class="login-layout">', unsafe_allow_html=True)
    st.markdown(
        """<section class="login-hero"><div class="login-mark">🛍️</div>
        <h2>KasirPro</h2><p>Kelola toko dan layani pelanggan dengan lebih mudah.</p></section>""",
        unsafe_allow_html=True,
    )
    tab_login, tab_register = st.tabs(["Masuk akun", "Buat akun"])

    with tab_login:
        st.markdown("### Selamat datang kembali")
        login_username = st.text_input("Username", key="login_username_input", placeholder="Username Anda")
        login_password = st.text_input("Password", type="password", key="login_pass_input", placeholder="Password Anda")
        if st.button("Masuk ke KasirPro", key="btn_login_submit", type="primary", use_container_width=True):
            if not login_username or not login_password:
                st.warning("Mohon isi username dan password.")
            else:
                conn = get_db_connection()
                if conn:
                    try:
                        with conn.cursor() as cursor:
                            cursor.execute(
                                "SELECT id, nama, username FROM users WHERE username = %s AND password = %s",
                                (login_username, hash_password(login_password)),
                            )
                            user_data = cursor.fetchone()
                        if user_data:
                            st.session_state.update({
                                "logged_in": True,
                                "user_id": user_data[0],
                                "nama": user_data[1],
                                "username": user_data[2],
                            })
                            st.rerun()
                        else:
                            st.error("Username atau password salah. Silakan coba lagi.")
                    except Exception as exc:
                        st.error(f"Terjadi kesalahan saat verifikasi login: {exc}")
                    finally:
                        conn.close()

    with tab_register:
        st.markdown("### Daftarkan kasir baru")
        reg_nama = st.text_input("Nama lengkap", key="reg_nama_input", placeholder="Nama Anda")
        reg_username = st.text_input("Username", key="reg_username_input", placeholder="Buat username")
        reg_password = st.text_input("Password", type="password", key="reg_pass_input", placeholder="Buat password")
        if st.button("Buat akun", key="btn_register_submit", type="primary", use_container_width=True):
            if not reg_nama or not reg_username or not reg_password:
                st.warning("Semua kolom wajib diisi.")
            else:
                conn = get_db_connection()
                if conn:
                    try:
                        with conn.cursor() as cursor:
                            cursor.execute("SELECT id FROM users WHERE username = %s", (reg_username,))
                            existing = cursor.fetchone()
                            if existing:
                                st.error(f"Username '{reg_username}' sudah terdaftar.")
                            else:
                                cursor.execute(
                                    "INSERT INTO users (nama, username, password) VALUES (%s, %s, %s)",
                                    (reg_nama, reg_username, hash_password(reg_password)),
                                )
                                conn.commit()
                                st.success("Akun berhasil dibuat. Silakan masuk melalui tab Masuk akun.")
                    except Exception as exc:
                        conn.rollback()
                        st.error(f"Gagal melakukan pendaftaran: {exc}")
                    finally:
                        conn.close()
    st.markdown("</main>", unsafe_allow_html=True)
