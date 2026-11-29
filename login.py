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
# TEMA LOGIN MODERN + MODE GELAP
# ---------------------------------------------------------
def inject_custom_css():
    dark_mode = st.session_state.get("dark_mode", False)
    if dark_mode:
        theme_css = """
        .stApp { background:#111814 !important; color:#e7eee8 !important; }
        [data-testid="stHeader"] { background:rgba(17,24,20,.9) !important; }
        [data-testid="stSidebar"] { background:#18211b !important; border-right:1px solid #2a382e !important; }
        [data-testid="stVerticalBlockBorderWrapper"] { background:#1b251e !important; border-color:#2b3a30 !important; }
        [data-testid="stVerticalBlockBorderWrapper"] h1,
        [data-testid="stVerticalBlockBorderWrapper"] h2,
        [data-testid="stVerticalBlockBorderWrapper"] h3 { color:#f0f5f0 !important; }
        [data-testid="stVerticalBlockBorderWrapper"] label { color:#c2cec4 !important; }
        [data-baseweb="tab-list"] { background:#1b251e !important; }
        [data-baseweb="tab"] { color:#c2cec4 !important; }
        [data-baseweb="tab"][aria-selected="true"] { color:#f0f5f0 !important; }
        .stTextInput [data-baseweb="input"] > div { background:#202c24 !important; border-color:#3a4a3e !important; }
        .stTextInput input { color:#f0f5f0 !important; }
        .stTextInput input::placeholder { color:#aab8ad !important; opacity:1; }
        [data-testid="stMarkdownContainer"] p,[data-testid="stMarkdownContainer"] li { color:#d5ded6; }
        [data-testid="stAlert"] { background:#202c24; }
        """
    else:
        theme_css = """
        .stApp { background:#f6f8f4 !important; color:#17211b !important; }
        [data-testid="stHeader"] { background:rgba(246,248,244,.88) !important; }
        [data-testid="stSidebar"] { background:#fff !important; border-right:1px solid #e8ece6 !important; }
        [data-testid="stVerticalBlockBorderWrapper"] { background:#fff !important; border-color:#e2e8f0 !important; }
        .stTextInput [data-baseweb="input"] > div { background:#F8FAFC !important; border:1px solid #CBD5E1 !important; }
        .stTextInput input { color:#0F172A !important; }
        .stTextInput input::placeholder { color:#64748B !important; opacity:1; }
        """

    st.markdown(
        f"""
        <style>
        .stApp {{ font-family:Inter,-apple-system,BlinkMacSystemFont,sans-serif; transition:background-color .55s ease,color .4s ease; }}
        [data-testid="stHeader"],[data-testid="stSidebar"],
        [data-baseweb="tab-list"],[data-baseweb="tab"],input,textarea,button {{
            transition:background-color .35s ease,color .35s ease,border-color .35s ease,box-shadow .35s ease,transform .25s ease !important;
        }}
        .block-container {{ padding-top:2.5rem; padding-bottom:2rem; }}
        .login-hero {{
            background:linear-gradient(130deg,#183f32,#237a53 70%,#79a94b);
            color:#FFFFFF; border-radius:19px; padding:28px 30px; margin-bottom:22px;
            box-shadow:0 12px 28px rgba(24,63,50,.16);
        }}
        .login-hero h2 {{ color:#FFFFFF !important; text-align:left; font-size:27px; margin:0 0 8px; }}
        .login-hero p {{ color:#FFFFFF !important; margin:0; font-size:14px; line-height:1.55; }}
        .stTabs [data-baseweb="tab-list"] {{ gap:8px; }}
        .stTabs [data-baseweb="tab"] {{ border-radius:10px; }}
        .stTabs [data-baseweb="tab-panel"] {{ padding-top:1.1rem; background:transparent !important; }}
        /* Form ditampilkan langsung di tab tanpa kartu/wrapper kosong. */
        .stTabs [data-testid="stVerticalBlockBorderWrapper"] {{
            background:transparent !important; border:0 !important; box-shadow:none !important;
        }}
        .stTabs [data-testid="stVerticalBlockBorderWrapper"] > div {{ background:transparent !important; }}
        .stTextInput [data-baseweb="input"] > div {{ border-radius:8px; min-height:42px; }}
        .stTextInput [data-baseweb="input"]:focus-within > div {{ border-color:#237a53 !important; box-shadow:0 0 0 3px rgba(35,122,83,.14) !important; }}
        .stTextInput input {{ border-radius:8px; }}
        .stButton > button {{ border-radius:8px; min-height:43px; font-weight:700; }}
        .stButton > button[kind="primary"] {{
            position:relative; isolation:isolate; overflow:hidden;
            background:linear-gradient(120deg,#183f32,#237a53 70%,#398b63);
            border:0; color:#fff; box-shadow:0 5px 14px rgba(35,122,83,.2);
        }}
        /* Liquid-style hover, adapted from abuayaan01's Uiverse component. */
        .stButton > button[kind="primary"]::before {{
            content:""; position:absolute; z-index:-1; left:-25%; bottom:-235%;
            width:150%; height:300%; border-radius:43%;
            background:linear-gradient(100deg,rgba(121,169,75,.85),rgba(68,160,125,.8));
            transition:bottom .55s cubic-bezier(.2,.8,.2,1);
        }}
        .stButton > button[kind="primary"]:hover::before {{
            bottom:-190%; animation:login-liquid 5s linear infinite;
        }}
        .stButton > button[kind="primary"] > div {{ position:relative; z-index:1; }}
        .stButton > button[kind="primary"]:hover {{
            background:linear-gradient(120deg,#123629,#1d6947 70%,#307a56);
            border:0; color:#fff; box-shadow:0 8px 18px rgba(35,122,83,.28); transform:translateY(-1px);
        }}
        @keyframes login-liquid {{ from {{ transform:rotate(0deg); }} to {{ transform:rotate(360deg); }} }}
        /* MIT License — copyright (c) 2023 Uiverse.io; component by abuayaan01: https://uiverse.io/abuayaan01/tall-mayfly-66 */
        /* Batasi lebar form agar judul tetap utuh dan kolom terasa seimbang. */
        div[data-testid="stHorizontalBlock"]:has(.login-hero) > div:nth-child(2) {{
            width:100%; max-width:450px; flex:1 1 450px !important; margin-inline:auto;
        }}
        .stTabs [data-baseweb="tab-panel"] h3 {{ font-size:clamp(22px, 2.2vw, 27px); line-height:1.25; }}
        @media (max-width:700px) {{
            .block-container {{ padding:1.25rem 1rem; }}
            .login-hero {{ padding:24px 22px; }}
            div[data-testid="stHorizontalBlock"]:has(.login-hero) > div:nth-child(2) {{ max-width:none; }}
        }}
        .theme-toggle-label {{ animation:themePop .45s cubic-bezier(.2,.8,.2,1); display:inline-block; }}
        @keyframes themePop {{ 0% {{transform:scale(.88) rotate(-12deg);opacity:.45}} 65% {{transform:scale(1.12) rotate(5deg)}} 100% {{transform:scale(1) rotate(0);opacity:1}} }}
        @media (prefers-reduced-motion: reduce) {{
            *,*::before,*::after {{ animation-duration:.01ms !important; transition-duration:.01ms !important; }}
        }}
        {theme_css}
        </style>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# INITIALISASI SESSION STATE
# ---------------------------------------------------------
for key, default in (("logged_in", False), ("user_id", None), ("nama", None), ("username", None), ("dark_mode", False)):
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
        f'<div class="theme-toggle-label" style="font-size:12px;color:#829087;padding:0 4px 8px">'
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
