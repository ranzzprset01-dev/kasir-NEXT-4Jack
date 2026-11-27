import hashlib

import psycopg2
import streamlit as st

import menu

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
# TEMA LOGIN MODERN
# ---------------------------------------------------------
def inject_custom_css():
    st.markdown(
        """
        <style>
        .stApp { background:#f6f8f4; color:#17211b; font-family:Inter,-apple-system,BlinkMacSystemFont,sans-serif; }
        [data-testid="stHeader"] { background:rgba(246,248,244,.88); }
        .block-container { padding-top:3rem; }
        .login-card { background:#fff; border:1px solid #e8ece6; border-radius:24px; padding:28px; box-shadow:0 18px 50px rgba(30,55,39,.08); }
        .login-hero { background:linear-gradient(130deg,#183f32,#237a53 70%,#79a94b); color:white; border-radius:19px; padding:26px; margin-bottom:22px; }
        .login-hero h2 { color:#fff; text-align:left; font-size:27px; margin:0 0 8px; }
        .login-hero p { color:#e0eee5; margin:0; font-size:14px; }
        .stButton > button { border-radius:11px; min-height:43px; font-weight:700; }
        .stButton > button[kind="primary"] { background:#237a53; border-color:#237a53; color:white; }
        .stTextInput input { border-radius:10px; }
        .stTabs [data-baseweb="tab-list"] { gap:8px; }
        .stTabs [data-baseweb="tab"] { border-radius:10px; }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# INITIALISASI SESSION STATE
# ---------------------------------------------------------
for key, default in (("logged_in", False), ("user_id", None), ("nama", None), ("username", None)):
    if key not in st.session_state:
        st.session_state[key] = default

inject_custom_css()

# ---------------------------------------------------------
# ALUR NAVIGASI UTAMA
# ---------------------------------------------------------
if st.session_state["logged_in"]:
    menu.render_app(get_db_connection)
else:
    spacer_left, center, spacer_right = st.columns([1, 1.15, 1])
    with center:
        st.markdown(
            """<div class="login-hero"><div style="font-size:36px;margin-bottom:12px">🛍️</div>
            <h2>KasirPro</h2><p>Kelola toko dan layani pelanggan dengan lebih mudah.</p></div>""",
            unsafe_allow_html=True,
        )
        tab_login, tab_register = st.tabs(["Masuk akun", "Buat akun"])

        with tab_login:
            st.markdown('<div class="login-card">', unsafe_allow_html=True)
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
            st.markdown("</div>", unsafe_allow_html=True)

        with tab_register:
            st.markdown('<div class="login-card">', unsafe_allow_html=True)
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
            st.markdown("</div>", unsafe_allow_html=True)
