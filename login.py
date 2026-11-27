import streamlit as st
import psycopg2
import hashlib
import menu

# ---------------------------------------------------------
# KONFIGURASI HALAMAN
# ---------------------------------------------------------
st.set_page_config(
    page_title="KasirPro - Aplikasi Kasir Modern",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# FUNGSI KONEKSI SUPABASE POSTGRESQL
# ---------------------------------------------------------
def get_db_connection():
    try:
        if "DATABASE_URL" in st.secrets:
            conn = psycopg2.connect(st.secrets["DATABASE_URL"])
            return conn
        else:
            # Menggunakan parameter terpisah jika disetel
            conn = psycopg2.connect(
                host=st.secrets.get("DB_HOST"),
                dbname=st.secrets.get("DB_NAME", "postgres"),
                user=st.secrets.get("DB_USER", "postgres"),
                password=st.secrets.get("DB_PASSWORD"),
                port=st.secrets.get("DB_PORT", 5432),
                sslmode="require"
            )
            return conn
    except Exception as e:
        st.error(f"❌ Gagal terhubung ke Database Supabase: {e}")
        st.info("💡 Pastikan konfigurasi `DATABASE_URL` sudah ditambahkan pada `.streamlit/secrets.toml` atau panel Secrets di Streamlit Cloud.")
        return None

# ---------------------------------------------------------
# FUNGSI KEAMANAN (HASH PASSWORD)
# ---------------------------------------------------------
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

# ---------------------------------------------------------
# INJEKSI CUSTOM CSS (THEME GLOSSY / GLASSMORPHISM)
# ---------------------------------------------------------
def inject_custom_css():
    st.markdown("""
    <style>
    /* Background Utama Gradient Deep Midnight Blue ke Indigo */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
        color: #f8fafc;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Container Glassmorphism Glossy */
    .glossy-card {
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(255, 255, 255, 0.18);
        border-radius: 20px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        padding: 30px;
        margin-bottom: 24px;
        transition: all 0.3s ease;
    }
    .glossy-card:hover {
        border-color: rgba(99, 102, 241, 0.5);
        box-shadow: 0 12px 40px 0 rgba(99, 102, 241, 0.25);
        transform: translateY(-2px);
    }

    /* Header Image Container */
    .header-img-container {
        text-align: center;
        margin-bottom: 20px;
    }
    .header-img-container img {
        width: 100%;
        max-height: 200px;
        object-fit: cover;
        border-radius: 14px;
        border: 1px solid rgba(255, 255, 255, 0.15);
        box-shadow: 0 4px 20px rgba(0,0,0,0.3);
    }

    /* Tombol Utama Bergaya Glow */
    .stButton > button {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
        color: #ffffff !important;
        font-weight: 600;
        border: none;
        border-radius: 12px;
        padding: 10px 24px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(99, 102, 241, 0.4);
        width: 100%;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        box-shadow: 0 6px 20px rgba(124, 58, 237, 0.6);
        transform: translateY(-2px);
        color: #ffffff !important;
    }

    /* Input Field Styling */
    .stTextInput > div > div > input {
        background-color: rgba(15, 23, 42, 0.7) !important;
        color: #ffffff !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 10px !important;
    }
    .stTextInput > div > div > input:focus {
        border-color: #8b5cf6 !important;
        box-shadow: 0 0 10px rgba(139, 92, 246, 0.5) !important;
    }

    /* Tab Customization */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background-color: rgba(15, 23, 42, 0.4);
        padding: 6px;
        border-radius: 14px;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    .stTabs [data-baseweb="tab"] {
        color: #94a3b8;
        border-radius: 10px;
        padding: 8px 20px;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background: rgba(99, 102, 241, 0.25) !important;
        color: #ffffff !important;
        border: 1px solid rgba(99, 102, 241, 0.5);
    }
    </style>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# INITIALISASI SESSION STATE
# ---------------------------------------------------------
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "user_id" not in st.session_state:
    st.session_state["user_id"] = None
if "nama" not in st.session_state:
    st.session_state["nama"] = None
if "username" not in st.session_state:
    st.session_state["username"] = None

# Terapkan styling
inject_custom_css()

# ---------------------------------------------------------
# ALUR NAVIGASI UTAMA
# ---------------------------------------------------------
if st.session_state["logged_in"]:
    # Jika sudah login, delegasikan ke modul menu
    menu.render_app(get_db_connection)
else:
    # Tampilkan Form Login / Register di Card Glossy Tengah
    col_spacer_left, col_center, col_spacer_right = st.columns([1, 2, 1])

    with col_center:
        st.markdown("""
        <div class="glossy-card">
            <div class="header-img-container">
                <img src="https://images.unsplash.com/photo-1556742049-0a67c5574f73?auto=format&fit=crop&w=1000&q=80" alt="Modern Digital POS">
            </div>
            <h2 style="text-align: center; color: #f8fafc; margin-bottom: 4px; font-weight: 700;">
                🛒 KasirPro Cloud
            </h2>
            <p style="text-align: center; color: #94a3b8; font-size: 14px; margin-bottom: 20px;">
                Sistem Point of Sale Modern Terintegrasi Supabase Cloud
            </p>
        </div>
        """, unsafe_allow_html=True)

        tab_login, tab_register = st.tabs(["🔐 Masuk Akun (Login)", "📝 Buat Akun Baru (Register)"])

        # =====================================================
        # TAB 1: FORM LOGIN
        # =====================================================
        with tab_login:
            st.markdown('<div class="glossy-card">', unsafe_allow_html=True)
            st.markdown("### 🔑 Masuk ke Sistem Kasir")
            
            login_username = st.text_input("Username", key="login_username_input", placeholder="Contoh: kasir_budi")
            login_password = st.text_input("Password", type="password", key="login_pass_input", placeholder="Masukkan password Anda")
            
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("🚀 Masuk Sekarang", key="btn_login_submit"):
                if not login_username or not login_password:
                    st.warning("⚠️ Mohon isi username dan password lengkap.")
                else:
                    conn = get_db_connection()
                    if conn:
                        try:
                            cursor = conn.cursor()
                            hashed_input_pwd = hash_password(login_password)
                            
                            # Query parameterized untuk mencegah SQL Injection
                            query = "SELECT id, nama, username FROM users WHERE username = %s AND password = %s;"
                            cursor.execute(query, (login_username, hashed_input_pwd))
                            user_data = cursor.fetchone()
                            
                            cursor.close()
                            conn.close()

                            if user_data:
                                # Simpan ke session state
                                st.session_state["logged_in"] = True
                                st.session_state["user_id"] = user_data[0]
                                st.session_state["nama"] = user_data[1]
                                st.session_state["username"] = user_data[2]
                                
                                st.success(f"🎉 Login berhasil! Selamat datang, **{user_data[1]}**.")
                                st.rerun()
                            else:
                                st.error("❌ Username atau password salah. Silakan coba lagi.")
                        except Exception as e:
                            st.error(f"Terjadi kesalahan saat verifikasi login: {e}")
            st.markdown('</div>', unsafe_allow_html=True)

        # =====================================================
        # TAB 2: FORM REGISTER
        # =====================================================
        with tab_register:
            st.markdown('<div class="glossy-card">', unsafe_allow_html=True)
            st.markdown("### 📝 Pendaftaran Kasir Baru")
            
            reg_nama = st.text_input("Nama Lengkap Kasir", key="reg_nama_input", placeholder="Contoh: Budi Pratama")
            reg_username = st.text_input("Username Akun", key="reg_username_input", placeholder="Contoh: budi123")
            reg_password = st.text_input("Password", type="password", key="reg_pass_input", placeholder="Buat password yang aman")
            
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("✨ Daftarkan Akun", key="btn_register_submit"):
                if not reg_nama or not reg_username or not reg_password:
                    st.warning("⚠️ Semua kolom wajib diisi!")
                else:
                    conn = get_db_connection()
                    if conn:
                        try:
                            cursor = conn.cursor()
                            # 1. Periksa apakah username sudah dipakai
                            cursor.execute("SELECT id FROM users WHERE username = %s;", (reg_username,))
                            existing = cursor.fetchone()
                            
                            if existing:
                                st.error(f"❌ Username '{reg_username}' sudah terdaftar. Silakan pilih username lain.")
                            else:
                                # 2. Simpan user baru dengan password yang di-hash
                                hashed_pwd = hash_password(reg_password)
                                insert_query = "INSERT INTO users (nama, username, password) VALUES (%s, %s, %s);"
                                cursor.execute(insert_query, (reg_nama, reg_username, hashed_pwd))
                                conn.commit()
                                
                                st.success("✅ Akun berhasil didaftarkan! Silakan beralih ke tab 'Masuk Akun' untuk login.")
                            cursor.close()
                            conn.close()
                        except Exception as e:
                            st.error(f"Gagal melakukan pendaftaran: {e}")
            st.markdown('</div>', unsafe_allow_html=True)
