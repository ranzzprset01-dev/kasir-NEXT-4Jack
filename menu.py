import streamlit as st
import pandas as pd
from datetime import date

# ---------------------------------------------------------
# DICTIONARY GAMBAR KATEGORI DINAMIS
# ---------------------------------------------------------
KATEGORI_IMAGES = {
    "Makanan & Minuman": "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?auto=format&fit=crop&w=800&q=80",
    "Elektronik & Gadget": "https://images.unsplash.com/photo-1519389950473-47ba0277781c?auto=format&fit=crop&w=800&q=80",
    "Fashion & Pakaian": "https://images.unsplash.com/photo-1489987707025-afc232f7ea0f?auto=format&fit=crop&w=800&q=80",
    "Kebutuhan Pokok (Sembako)": "https://images.unsplash.com/photo-1542838132-92c53300491e?auto=format&fit=crop&w=800&q=80",
    "Kesehatan & Farmasi": "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?auto=format&fit=crop&w=800&q=80",
    "Alat Tulis & Kantor": "https://images.unsplash.com/photo-1583485088034-697b5bc54ccd?auto=format&fit=crop&w=800&q=80"
}

# ---------------------------------------------------------
# INJEKSI CSS GLOSSY TAMBAHAN KHUSUS MENU & DASHBOARD
# ---------------------------------------------------------
def inject_menu_css():
    st.markdown("""
    <style>
    /* Styling Sidebar Glassmorphism */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(15, 23, 42, 0.95) 0%, rgba(30, 27, 75, 0.95) 100%) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.12);
        box-shadow: 4px 0 24px rgba(0,0,0,0.4);
    }
    
    /* Card Metrik Glossy */
    .metric-card {
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(255, 255, 255, 0.18);
        border-radius: 20px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.35);
        padding: 24px;
        text-align: center;
        transition: all 0.3s ease;
    }
    .metric-card:hover {
        transform: translateY(-5px);
        border-color: rgba(99, 102, 241, 0.6);
        box-shadow: 0 12px 35px rgba(99, 102, 241, 0.3);
    }
    .metric-title {
        color: #94a3b8;
        font-size: 14px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 8px;
    }
    .metric-value {
        color: #f8fafc;
        font-size: 26px;
        font-weight: 700;
        background: linear-gradient(90deg, #38bdf8, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    /* Struk Preview Glossy */
    .receipt-box {
        background: rgba(15, 23, 42, 0.75);
        backdrop-filter: blur(14px);
        border: 1px dashed rgba(255, 255, 255, 0.3);
        border-radius: 18px;
        padding: 24px;
        color: #e2e8f0;
        font-family: 'Courier New', Courier, monospace;
        box-shadow: 0 8px 25px rgba(0,0,0,0.4);
    }
    .receipt-header {
        text-align: center;
        border-bottom: 1px dashed rgba(255, 255, 255, 0.3);
        padding-bottom: 12px;
        margin-bottom: 14px;
    }
    .receipt-total {
        border-top: 1px dashed rgba(255, 255, 255, 0.3);
        padding-top: 12px;
        margin-top: 14px;
        font-weight: bold;
        font-size: 18px;
        color: #38bdf8;
    }

    /* Gambar Banner Menu */
    .menu-banner-img {
        width: 100%;
        height: 180px;
        object-fit: cover;
        border-radius: 16px;
        margin-bottom: 18px;
        border: 1px solid rgba(255, 255, 255, 0.15);
        box-shadow: 0 6px 25px rgba(0,0,0,0.3);
    }

    /* Tombol Logout Merah Glossy */
    .btn-logout button {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.8) 0%, rgba(185, 28, 28, 0.9) 100%) !important;
        border: 1px solid rgba(248, 113, 113, 0.3) !important;
        box-shadow: 0 4px 15px rgba(239, 68, 68, 0.3) !important;
    }
    .btn-logout button:hover {
        background: linear-gradient(135deg, rgba(220, 38, 38, 1) 0%, rgba(153, 27, 27, 1) 100%) !important;
        box-shadow: 0 6px 20px rgba(239, 68, 68, 0.6) !important;
        transform: translateY(-2px);
    }
    </style>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# FUNGSI UTAMA RENDER APLIKASI KASIR
# ---------------------------------------------------------
def render_app(get_db_connection):
    inject_menu_css()

    user_id = st.session_state.get("user_id")
    user_name = st.session_state.get("nama", "Kasir")
    username = st.session_state.get("username", "user")

    # -----------------------------------------------------
    # SIDEBAR NAVIGASI
    # -----------------------------------------------------
    with st.sidebar:
        # Logo dan Header Toko
        st.markdown("""
        <div style="text-align: center; padding: 10px 0 15px 0;">
            <img src="https://images.unsplash.com/photo-1534452203293-494d7ddbf7e0?auto=format&fit=crop&w=400&q=80" 
                 style="width: 85px; height: 85px; border-radius: 50%; object-fit: cover; border: 2px solid #818cf8; box-shadow: 0 4px 15px rgba(129, 140, 248, 0.4);">
            <h3 style="color: #ffffff; margin-top: 10px; margin-bottom: 2px; font-weight: 700;">Toko Sejahtera</h3>
            <span style="background: rgba(99, 102, 241, 0.2); color: #a5b4fc; padding: 3px 10px; border-radius: 12px; font-size: 12px; border: 1px solid rgba(99, 102, 241, 0.4);">
                POS Cloud Edition
            </span>
        </div>
        """, unsafe_allow_html=True)

        # Kartu Info Kasir Aktif
        st.markdown(f"""
        <div style="background: rgba(255, 255, 255, 0.05); border-radius: 14px; padding: 12px; border: 1px solid rgba(255, 255, 255, 0.1); margin-bottom: 15px;">
            <div style="font-size: 11px; color: #94a3b8; text-transform: uppercase;">Petugas Kasir</div>
            <div style="font-weight: 600; color: #f8fafc; font-size: 14px;">👤 {user_name}</div>
            <div style="font-size: 12px; color: #38bdf8;">@{username}</div>
        </div>
        """, unsafe_allow_html=True)

        # Pilihan Menu
        selected_menu = st.radio(
            "Navigasi Menu:",
            ["📊 Dashboard / Beranda", "➕ Tambah / Input Data", "📋 Lihat Data Penjualan"],
            index=0
        )

        st.markdown("---")
        
        # Tombol Logout
        st.markdown('<div class="btn-logout">', unsafe_allow_html=True)
        if st.button("🚪 Keluar (Logout)", key="sidebar_logout_btn"):
            st.session_state["logged_in"] = False
            st.session_state["user_id"] = None
            st.session_state["nama"] = None
            st.session_state["username"] = None
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    # -----------------------------------------------------
    # HALAMAN 1: DASHBOARD / BERANDA
    # -----------------------------------------------------
    if selected_menu == "📊 Dashboard / Beranda":
        # Banner Kasir Modern
        st.markdown("""
        <img class="menu-banner-img" src="https://images.unsplash.com/photo-1556740738-b6a63e27c4df?auto=format&fit=crop&w=1200&q=80" alt="Kasir Banner">
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <h2 style="color: #ffffff; font-weight: 700; margin-bottom: 4px;">
            Halo, {user_name}! 👋
        </h2>
        <p style="color: #94a3b8; font-size: 15px; margin-bottom: 24px;">
            Selamat datang kembali di panel kasir. Pantau performa transaksi dan pendapatan harian Anda secara real-time.
        </p>
        """, unsafe_allow_html=True)

        # Query Ringkasan Data dari Supabase
        total_transaksi = 0
        total_barang = 0
        total_omset = 0

        conn = get_db_connection()
        if conn:
            try:
                cur = conn.cursor()
                query_stats = """
                SELECT 
                    COUNT(id_transaksi) AS total_transaksi,
                    COALESCE(SUM(jumlah), 0) AS total_barang,
                    COALESCE(SUM(total_harga), 0) AS total_omset
                FROM transaksi_penjualan
                WHERE user_id = %s;
                """
                cur.execute(query_stats, (user_id,))
                stats = cur.fetchone()
                if stats:
                    total_transaksi = stats[0]
                    total_barang = stats[1]
                    total_omset = stats[2]
                cur.close()
                conn.close()
            except Exception as e:
                st.error(f"Gagal memuat ringkasan data: {e}")

        # Tampilan 3 Kartu Metrik Glossy
        col_m1, col_m2, col_m3 = st.columns(3)
        with col_m1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">🧾 Total Transaksi</div>
                <div class="metric-value">{total_transaksi:,}</div>
                <div style="font-size: 12px; color: #94a3b8; margin-top: 5px;">Transaksi tercatat</div>
            </div>
            """, unsafe_allow_html=True)

        with col_m2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">📦 Total Barang Terjual</div>
                <div class="metric-value">{total_barang:,} <span style="font-size: 16px; color: #94a3b8;">pcs</span></div>
                <div style="font-size: 12px; color: #94a3b8; margin-top: 5px;">Kuantitas produk</div>
            </div>
            """, unsafe_allow_html=True)

        with col_m3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">💰 Total Pendapatan</div>
                <div class="metric-value">Rp {total_omset:,.0f}</div>
                <div style="font-size: 12px; color: #94a3b8; margin-top: 5px;">Akumulasi omset kasir</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Petunjuk Cepat Aplikasi
        st.markdown("""
        <div class="glossy-card">
            <h4 style="color: #38bdf8; margin-top: 0;">💡 Panduan Cepat Operasional Kasir</h4>
            <ul style="color: #cbd5e1; font-size: 14px; line-height: 1.8;">
                <li>Gunakan menu <b>➕ Tambah / Input Data</b> untuk merekam penjualan baru dengan kalkulasi otomatis dan preview struk real-time.</li>
                <li>Semua data penjualan disimpan secara permanen di database PostgreSQL cloud <b>Supabase</b>.</li>
                <li>Menu <b>📋 Lihat Data Penjualan</b> memungkinkan Anda menyaring, meninjau riwayat transaksi, dan mengunduh laporan penjualan dalam format CSV.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # -----------------------------------------------------
    # HALAMAN 2: TAMBAH / INPUT DATA TRANSAKSI
    # -----------------------------------------------------
    elif selected_menu == "➕ Tambah / Input Data":
        st.markdown("""
        <img class="menu-banner-img" src="https://images.unsplash.com/photo-1556742044-3c52d6e88c62?auto=format&fit=crop&w=1200&q=80" alt="Input Transaksi">
        """, unsafe_allow_html=True)

        st.markdown("""
        <h2 style="color: #ffffff; font-weight: 700; margin-bottom: 2px;">Input Transaksi Penjualan Baru</h2>
        <p style="color: #94a3b8; font-size: 14px; margin-bottom: 20px;">Lengkapi data rincian belanja pelanggan di bawah ini.</p>
        """, unsafe_allow_html=True)

        col_form, col_preview = st.columns([1.1, 0.9])

        # Kolom Kiri: Formulir Input
        with col_form:
            st.markdown('<div class="glossy-card">', unsafe_allow_html=True)
            st.markdown("#### 📝 Formulir Transaksi")

            input_tanggal = st.date_input("Tanggal Transaksi", value=date.today())
            input_pelanggan = st.text_input("Nama Pelanggan", placeholder="Contoh: Ibu Rina / Pelanggan Umum")
            
            kategori_list = list(KATEGORI_IMAGES.keys())
            input_kategori = st.selectbox("Kategori Produk", kategori_list)

            input_barang = st.text_input("Nama Barang / Produk", placeholder="Contoh: Beras Premium 5kg / Kopi Arabika")
            
            col_hrg, col_qty = st.columns(2)
            with col_hrg:
                input_harga = st.number_input("Harga Satuan (Rp)", min_value=100, value=15000, step=500)
            with col_qty:
                input_jumlah = st.number_input("Jumlah (Qty)", min_value=1, value=1, step=1)

            calculated_total = int(input_harga * input_jumlah)

            input_pembayaran = st.selectbox(
                "Metode Pembayaran",
                ["Tunai / Cash", "QRIS", "Transfer Bank (BCA / Mandiri / BRI)", "Kartu Debit / Kredit"]
            )

            st.markdown("<br>", unsafe_allow_html=True)
            simpan_transaksi = st.button("💾 Simpan Data Transaksi", key="btn_save_tx")

            st.markdown('</div>', unsafe_allow_html=True)

        # Kolom Kanan: Preview Struk Glossy & Gambar Dinamis
        with col_preview:
            # Tampilkan Gambar Dinamis Sesuai Kategori
            img_url = KATEGORI_IMAGES.get(input_kategori, KATEGORI_IMAGES["Makanan & Minuman"])
            st.markdown(f"""
            <div style="margin-bottom: 16px;">
                <img src="{img_url}" style="width: 100%; height: 160px; object-fit: cover; border-radius: 16px; border: 1px solid rgba(255,255,255,0.15); box-shadow: 0 4px 15px rgba(0,0,0,0.3);">
            </div>
            """, unsafe_allow_html=True)

            # Live Struk Preview
            display_pelanggan = input_pelanggan if input_pelanggan.strip() else "Pelanggan Umum"
            display_barang = input_barang if input_barang.strip() else "Nama Barang"

            st.markdown(f"""
            <div class="receipt-box">
                <div class="receipt-header">
                    <h3 style="margin: 0; color: #ffffff; letter-spacing: 2px;">STRUK PENJUALAN</h3>
                    <small>TOKO SEJAHTERA POS CLOUD</small><br>
                    <small>Tanggal: {input_tanggal.strftime('%d-%m-%Y')}</small><br>
                    <small>Kasir: {user_name}</small>
                </div>
                <div style="font-size: 13px; line-height: 1.6;">
                    <div><b>Pelanggan:</b> {display_pelanggan}</div>
                    <div><b>Kategori :</b> {input_kategori}</div>
                    <hr style="border: 0.5px dashed rgba(255,255,255,0.2); margin: 8px 0;">
                    <div style="display: flex; justify-content: space-between;">
                        <span>{display_barang}</span>
                    </div>
                    <div style="display: flex; justify-content: space-between; color: #94a3b8;">
                        <span>{input_jumlah} pcs x Rp {input_harga:,.0f}</span>
                        <span>Rp {calculated_total:,.0f}</span>
                    </div>
                </div>
                <div class="receipt-total" style="display: flex; justify-content: space-between;">
                    <span>TOTAL:</span>
                    <span>Rp {calculated_total:,.0f}</span>
                </div>
                <div style="font-size: 12px; margin-top: 8px; color: #a5b4fc; text-align: right;">
                    Metode: {input_pembayaran}
                </div>
                <div style="text-align: center; margin-top: 14px; font-size: 11px; color: #64748b;">
                    *** Terima Kasih Telah Berbelanja ***
                </div>
            </div>
            """, unsafe_allow_html=True)

        # Proses Penyimpanan ke Supabase
        if simpan_transaksi:
            if not input_pelanggan.strip() or not input_barang.strip():
                st.warning("⚠️ Mohon isi Nama Pelanggan dan Nama Barang terlebih dahulu!")
            else:
                conn = get_db_connection()
                if conn:
                    try:
                        cur = conn.cursor()
                        insert_query = """
                        INSERT INTO transaksi_penjualan (
                            user_id, tanggal, nama_pelanggan, nama_barang,
                            kategori, harga_satuan, jumlah, total_harga, metode_pembayaran
                        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s);
                        """
                        cur.execute(insert_query, (
                            user_id,
                            input_tanggal,
                            input_pelanggan.strip(),
                            input_barang.strip(),
                            input_kategori,
                            int(input_harga),
                            int(input_jumlah),
                            int(calculated_total),
                            input_pembayaran
                        ))
                        conn.commit()
                        cur.close()
                        conn.close()

                        st.success(f"✅ Transaksi '{input_barang}' (Rp {calculated_total:,.0f}) berhasil disimpan ke Supabase!")
                        st.balloons()
                    except Exception as e:
                        st.error(f"❌ Gagal menyimpan transaksi: {e}")

    # -----------------------------------------------------
    # HALAMAN 3: LIHAT DATA PENJUALAN
    # -----------------------------------------------------
    elif selected_menu == "📋 Lihat Data Penjualan":
        # Header Gambar Laporan Keuangan
        st.markdown("""
        <img class="menu-banner-img" src="https://images.unsplash.com/photo-1551836022-d5d88e9218df?auto=format&fit=crop&w=1200&q=80" alt="Laporan Keuangan">
        """, unsafe_allow_html=True)

        st.markdown("""
        <h2 style="color: #ffffff; font-weight: 700; margin-bottom: 2px;">Riwayat Transaksi Penjualan</h2>
        <p style="color: #94a3b8; font-size: 14px; margin-bottom: 20px;">Daftar transaksi penjualan yang diinput oleh akun Anda.</p>
        """, unsafe_allow_html=True)

        conn = get_db_connection()
        if conn:
            try:
                cur = conn.cursor()
                query_data = """
                SELECT 
                    id_transaksi,
                    tanggal,
                    nama_pelanggan,
                    nama_barang,
                    kategori,
                    harga_satuan,
                    jumlah,
                    total_harga,
                    metode_pembayaran
                FROM transaksi_penjualan
                WHERE user_id = %s
                ORDER BY id_transaksi DESC;
                """
                cur.execute(query_data, (user_id,))
                rows = cur.fetchall()
                cur.close()
                conn.close()

                if rows:
                    df = pd.DataFrame(rows, columns=[
                        "ID Transaksi",
                        "Tanggal",
                        "Nama Pelanggan",
                        "Nama Barang",
                        "Kategori",
                        "Harga Satuan (Rp)",
                        "Jumlah (Qty)",
                        "Total Harga (Rp)",
                        "Metode Pembayaran"
                    ])

                    # Tampilkan metrik ringkas di atas tabel
                    col_t1, col_t2 = st.columns(2)
                    with col_t1:
                        st.info(f"📊 Menampilkan **{len(df)}** catatan transaksi.")
                    with col_t2:
                        total_omset_table = df["Total Harga (Rp)"].sum()
                        st.success(f"💰 Total Penjualan: **Rp {total_omset_table:,.0f}**")

                    # Tampilkan tabel interaktif Streamlit
                    st.dataframe(
                        df,
                        use_container_width=True,
                        column_config={
                            "ID Transaksi": st.column_config.NumberColumn(format="%d"),
                            "Harga Satuan (Rp)": st.column_config.NumberColumn(format="Rp %d"),
                            "Total Harga (Rp)": st.column_config.NumberColumn(format="Rp %d"),
                            "Jumlah (Qty)": st.column_config.NumberColumn(format="%d pcs")
                        }
                    )

                    # Fitur Download Laporan CSV
                    csv_data = df.to_csv(index=False).encode('utf-8')
                    st.download_button(
                        label="📥 Unduh Laporan CSV",
                        data=csv_data,
                        file_name=f"Laporan_Penjualan_{username}_{date.today().strftime('%Y%m%d')}.csv",
                        mime="text/csv"
                    )
                else:
                    st.markdown("""
                    <div class="glossy-card" style="text-align: center;">
                        <h4 style="color: #94a3b8; margin: 0;">Belum ada data transaksi yang tercatat.</h4>
                        <p style="color: #64748b; font-size: 14px;">Silakan tambahkan data melalui menu <b>➕ Tambah / Input Data</b>.</p>
                    </div>
                    """, unsafe_allow_html=True)

            except Exception as e:
                st.error(f"❌ Gagal mengambil riwayat transaksi: {e}")
