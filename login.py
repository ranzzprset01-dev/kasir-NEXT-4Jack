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


# ---------------------------------------------------------
# TEMA LOGIN RED NOIR
# ---------------------------------------------------------
def inject_custom_css():
    dark_mode = st.session_state.get("dark_mode", True)
    if dark_mode:
        theme_css = """
        .stApp {
            background:
                radial-gradient(ellipse at 50% 34%, rgba(127, 13, 30, .19), transparent 44%),
                linear-gradient(180deg, #130608 0%, #080708 48%, #050506 100%) !important;
            color:#f4f4f5 !important;
        }
        [data-testid="stHeader"] { background:rgba(5,5,6,.72) !important; }
        [data-testid="stSidebar"] { background:#09090b !important; border-right:1px solid rgba(255,255,255,.08) !important; }
        [data-testid="stVerticalBlockBorderWrapper"] { background:#111113 !important; border-color:#29292d !important; }
        [data-testid="stVerticalBlockBorderWrapper"] h1,
        [data-testid="stVerticalBlockBorderWrapper"] h2,
        [data-testid="stVerticalBlockBorderWrapper"] h3 { color:#fafafa !important; }
        [data-testid="stVerticalBlockBorderWrapper"] label { color:#d4d4d8 !important; }
        [data-baseweb="tab-list"] { background:rgba(255,255,255,.035) !important; border:1px solid rgba(255,255,255,.08); border-radius:12px; }
        [data-baseweb="tab"] { color:#a1a1aa !important; }
        [data-baseweb="tab"][aria-selected="true"] { color:#fff !important; }
        .stTextInput [data-baseweb="input"] > div { background:#101012 !important; border-color:#3f3f46 !important; }
        .stTextInput input { color:#fafafa !important; }
        .stTextInput input::placeholder { color:#a1a1aa !important; opacity:1; }
        [data-testid="stMarkdownContainer"] p,[data-testid="stMarkdownContainer"] li { color:#d4d4d8; }
        [data-testid="stAlert"] { background:#18181b; }
        """
    else:
        theme_css = """
        .stApp { background:#f7f7f8 !important; color:#18181b !important; }
        [data-testid="stHeader"] { background:rgba(247,247,248,.9) !important; }
        [data-testid="stSidebar"] { background:#fff !important; border-right:1px solid #e4e4e7 !important; }
        [data-testid="stVerticalBlockBorderWrapper"] { background:#fff !important; border-color:#e4e4e7 !important; }
        [data-baseweb="tab-list"] { background:#f1f1f3 !important; border-radius:12px; }
        [data-baseweb="tab"] { color:#52525b !important; }
        [data-baseweb="tab"][aria-selected="true"] { color:#18181b !important; }
        .stTextInput [data-baseweb="input"] > div { background:#fff !important; border:1px solid #d4d4d8 !important; }
        .stTextInput input { color:#18181b !important; }
        .stTextInput input::placeholder { color:#71717a !important; opacity:1; }
        """

    st.markdown(
        f"""
        <style>
        @property --gradient-angle {{ syntax:"<angle>"; initial-value:0deg; inherits:false; }}
        @keyframes red-border-spin {{ to {{ --gradient-angle:360deg; }} }}
        @keyframes login-fade-up {{ from {{ opacity:0; transform:translateY(14px); }} to {{ opacity:1; transform:translateY(0); }} }}

        .stApp {{
            font-family:Inter,-apple-system,BlinkMacSystemFont,sans-serif;
            transition:background-color .45s ease,color .35s ease;
            background-attachment:fixed !important;
        }}
        [data-testid="stHeader"],[data-testid="stSidebar"],
        [data-baseweb="tab-list"],[data-baseweb="tab"],input,textarea,button {{
            transition:background-color .3s ease,color .3s ease,border-color .3s ease,box-shadow .3s ease,transform .25s ease !important;
        }}
        .block-container {{ padding-top:2.5rem; padding-bottom:2rem; }}

        .login-hero {{
            position:relative; isolation:isolate; overflow:hidden;
            background:linear-gradient(135deg,rgba(24,12,15,.98),rgba(12,12,14,.97) 68%,rgba(38,10,16,.96));
            color:#fff; border:1px solid rgba(255,255,255,.1); border-radius:20px;
            padding:30px 32px; margin-bottom:22px;
            box-shadow:0 20px 55px rgba(0,0,0,.32),0 0 42px rgba(239,35,60,.08);
            animation:login-fade-up .65s ease both;
        }}
        .login-hero::after {{
            content:""; position:absolute; z-index:-1; width:230px; height:230px;
            right:-80px; top:-130px; border-radius:50%;
            background:radial-gradient(circle,rgba(239,35,60,.24),transparent 70%);
        }}
        .login-hero h2 {{ color:#fff !important; text-align:left; font-size:29px; letter-spacing:-.04em; margin:0 0 8px; }}
        .login-hero p {{ color:#d4d4d8 !important; margin:0; font-size:14px; line-height:1.6; }}
        .login-hero > div:first-child {{ filter:drop-shadow(0 0 12px rgba(239,35,60,.5)); }}

        .stTabs [data-baseweb="tab-list"] {{ gap:8px; padding:5px; }}
        .stTabs [data-baseweb="tab"] {{ border-radius:9px; }}
        .stTabs [data-baseweb="tab-panel"] {{ padding-top:1.15rem; background:transparent !important; }}
        /* Form ditampilkan langsung di tab; hilangkan card/wrapper kosong. */
        .stTabs [data-testid="stVerticalBlockBorderWrapper"] {{
            background:transparent !important; border:0 !important; box-shadow:none !important;
        }}
        .stTabs [data-testid="stVerticalBlockBorderWrapper"] > div {{ background:transparent !important; }}
        .stTabs [data-baseweb="tab-panel"] h3 {{ color:#f4f4f5; font-size:clamp(22px,2.2vw,27px); line-height:1.25; letter-spacing:-.035em; }}
        .stTextInput [data-baseweb="input"] > div {{ border-radius:9px; min-height:44px; }}
        .stTextInput [data-baseweb="input"]:focus-within > div {{ border-color:#ef233c !important; box-shadow:0 0 0 3px rgba(239,35,60,.16) !important; }}
        .stTextInput input {{ border-radius:9px; }}

        .stButton > button {{ border-radius:10px; min-height:46px; font-weight:700; }}
        .stButton > button[kind="primary"] {{
            --gradient-angle:0deg;
            position:relative; isolation:isolate; overflow:hidden;
            color:#fff !important; border:1px solid transparent !important;
            border-radius:999px !important;
            background:linear-gradient(#0b090a,#0b090a) padding-box,
                conic-gradient(from var(--gradient-angle),transparent 0%,#ef233c 12%,#ff6476 24%,transparent 42%,transparent 100%) border-box !important;
            box-shadow:0 8px 26px rgba(239,35,60,.17);
            animation:red-border-spin 3s linear infinite;
        }}
        .stButton > button[kind="primary"]::before {{
            content:""; position:absolute; inset:1px; z-index:-1; border-radius:inherit;
            background:radial-gradient(circle at 50% 50%,rgba(255,255,255,.5) .6px,transparent .8px);
            background-size:5px 5px; opacity:.10; pointer-events:none;
        }}
        .stButton > button[kind="primary"]:hover {{
            color:#fff !important; box-shadow:0 10px 32px rgba(239,35,60,.32),0 0 18px rgba(239,35,60,.14);
            transform:translateY(-2px);
        }}
        .stButton > button[kind="primary"]:active {{ transform:translateY(0) scale(.99); }}

        /* Batasi lebar agar form tetap terpusat dan judul tampil utuh. */
        div[data-testid="stHorizontalBlock"]:has(.login-hero) > div:nth-child(2) {{
            width:100%; max-width:460px; flex:1 1 460px !important; margin-inline:auto;
        }}
        @media (max-width:700px) {{
            .block-container {{ padding:1.25rem 1rem; }}
            .login-hero {{ padding:25px 23px; }}
            div[data-testid="stHorizontalBlock"]:has(.login-hero) > div:nth-child(2) {{ max-width:none; }}
        }}
        .theme-toggle-label {{ animation:login-fade-up .45s ease both; display:inline-block; }}
        @media (prefers-reduced-motion:reduce) {{
            *,*::before,*::after {{ animation-duration:.01ms !important; animation-iteration-count:1 !important; transition-duration:.01ms !important; }}
        }}
        {theme_css}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_quick_actions():
    """Render responsive, app-connected 3D shortcuts for signed-in users."""
    st.markdown(
        """
        <style>
        .st-key-quick-actions [data-testid="stHorizontalBlock"] {
            display:grid !important;
            grid-template-columns:repeat(4,minmax(0,1fr));
            gap:clamp(10px,2vw,24px);
            align-items:stretch;
        }
        .st-key-quick-actions [data-testid="column"] { width:100% !important; min-width:0 !important; }
        .st-key-quick-actions .stButton { height:100%; }
        .st-key-quick-actions .stButton > button {
            width:100%; min-height:130px; height:100%; padding:16px 10px;
            display:flex; flex-direction:column; justify-content:center; align-items:center; gap:9px;
            color:#fff !important; font-size:16px; font-weight:700;
            border:1px solid rgba(255,255,255,.16) !important; border-radius:14px !important;
            background:linear-gradient(145deg,#022c43,#053f5e) !important;
            box-shadow:0 10px 25px rgba(0,0,0,.42),inset 0 1px 0 rgba(255,255,255,.12) !important;
            transform-style:preserve-3d; perspective:1000px;
            transition:transform .4s cubic-bezier(.18,.9,.32,1),box-shadow .3s,filter .3s !important;
        }
        .st-key-quick-actions [data-testid="column"]:nth-child(2) .stButton > button {
            background:linear-gradient(145deg,#24104f,#3a0ca3) !important;
        }
        .st-key-quick-actions [data-testid="column"]:nth-child(3) .stButton > button {
            background:linear-gradient(145deg,#5a3d00,#f59e0b) !important;
        }
        .st-key-quick-actions [data-testid="column"]:nth-child(4) .stButton > button {
            background:linear-gradient(145deg,#004d40,#10b981) !important;
        }
        .st-key-quick-actions .stButton > button:hover {
            transform:rotateX(8deg) rotateY(-6deg) translateY(-5px) !important;
            box-shadow:0 16px 30px rgba(0,0,0,.5),0 0 18px rgba(6,182,212,.2) !important;
            filter:brightness(1.12);
        }
        .st-key-quick-actions [data-testid="column"]:nth-child(2) .stButton > button:hover { box-shadow:0 16px 30px rgba(0,0,0,.5),0 0 18px rgba(124,58,237,.35) !important; }
        .st-key-quick-actions [data-testid="column"]:nth-child(3) .stButton > button:hover { box-shadow:0 16px 30px rgba(0,0,0,.5),0 0 18px rgba(245,158,11,.35) !important; }
        .st-key-quick-actions [data-testid="column"]:nth-child(4) .stButton > button:hover { box-shadow:0 16px 30px rgba(0,0,0,.5),0 0 18px rgba(16,185,129,.35) !important; }
        .st-key-quick-actions .stButton > button:active {
            transform:translateY(2px) scale(.97) !important;
            animation:quick-action-pulse .5s ease;
        }
        .st-key-quick-actions .stButton > button:focus-visible {
            outline:3px solid rgba(255,255,255,.85) !important; outline-offset:3px;
        }
        @keyframes quick-action-pulse { 50% { filter:brightness(1.35); } }
        @media(max-width:760px) {
            .st-key-quick-actions [data-testid="stHorizontalBlock"] { grid-template-columns:repeat(2,minmax(0,1fr)); }
            .st-key-quick-actions .stButton > button { min-height:112px; }
        }
        @media(max-width:360px) {
            .st-key-quick-actions [data-testid="stHorizontalBlock"] { grid-template-columns:1fr; }
            .st-key-quick-actions .stButton > button { min-height:88px; }
        }
        @media(prefers-reduced-motion:reduce) {
            .st-key-quick-actions .stButton > button { transition:none !important; }
            .st-key-quick-actions .stButton > button:active { animation:none !important; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("#### Akses cepat")
    with st.container(key="quick-actions"):
        columns = st.columns(4, gap="small")
        actions = [
            ("▶️", "Start", "Kasir / Produk"),
            ("⭐", "Favorite", "Dashboard"),
            ("✓", "Confirm", "Riwayat transaksi"),
            ("⚙️", "Settings", None),
        ]
        for column, (icon, label, destination) in zip(columns, actions):
            with column:
                if st.button(f"{icon}\n{label}", key=f"quick_action_{label.lower()}", use_container_width=True):
                    if destination:
                        st.session_state["kasir_navigation"] = destination
                    else:
                        st.session_state["dark_mode"] = not st.session_state.get("dark_mode", True)
                    st.rerun()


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
        f'<div class="theme-toggle-label" style="font-size:12px;color:#a1a1aa;padding:0 4px 8px">'
        f'{"Mode gelap aktif" if dark_mode else "Mode terang aktif"}</div>',
        unsafe_allow_html=True,
    )

inject_custom_css()

# ---------------------------------------------------------
# ALUR NAVIGASI UTAMA
# ---------------------------------------------------------
if st.session_state["logged_in"]:
    menu.render_app(get_db_connection)
    # Inject after menu styling so the glass theme consistently wins on every view.
    inject_glass_css()
    render_quick_actions()
else:
    spacer_left, center, spacer_right = st.columns([1, 1.5, 1])
    with center:
        st.markdown(
            """<div class="login-hero"><div style="font-size:36px;margin-bottom:12px">🛍️</div>
            <h2>KasirPro</h2><p>Kelola toko dan layani pelanggan dengan lebih mudah.</p></div>""",
            unsafe_allow_html=True,
        )
        tab_login, tab_register = st.tabs(["Masuk akun", "Buat akun"])

        # Keep the form directly in each tab; bordered Streamlit containers created
        # an unnecessary blank-looking card beneath the tab content.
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
