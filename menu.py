import html
from datetime import date

import pandas as pd
import streamlit as st


# Katalog demo lokal: setiap item menjadi satu baris transaksi saat checkout.
PRODUCTS = [
    {"id": "kopi-susu", "name": "Kopi Susu Gula Aren", "category": "Makanan & Minuman", "price": 18000, "emoji": "☕", "tag": "Favorit"},
    {"id": "matcha", "name": "Matcha Latte", "category": "Makanan & Minuman", "price": 22000, "emoji": "🍵", "tag": "Baru"},
    {"id": "croissant", "name": "Croissant Butter", "category": "Makanan & Minuman", "price": 16000, "emoji": "🥐", "tag": "Best seller"},
    {"id": "roti-cokelat", "name": "Roti Cokelat", "category": "Makanan & Minuman", "price": 12000, "emoji": "🍞", "tag": ""},
    {"id": "air-mineral", "name": "Air Mineral 600 ml", "category": "Makanan & Minuman", "price": 5000, "emoji": "💧", "tag": ""},
    {"id": "jus-jeruk", "name": "Jus Jeruk Segar", "category": "Makanan & Minuman", "price": 15000, "emoji": "🍊", "tag": "Segar"},
    {"id": "beras", "name": "Beras Premium 5 kg", "category": "Sembako", "price": 76000, "emoji": "🍚", "tag": "Hemat"},
    {"id": "minyak", "name": "Minyak Goreng 1 L", "category": "Sembako", "price": 18500, "emoji": "🫒", "tag": ""},
    {"id": "gula", "name": "Gula Pasir 1 kg", "category": "Sembako", "price": 17000, "emoji": "🧂", "tag": ""},
    {"id": "telur", "name": "Telur Ayam 1 kg", "category": "Sembako", "price": 29500, "emoji": "🥚", "tag": ""},
    {"id": "mi-instan", "name": "Mi Instan Goreng", "category": "Sembako", "price": 3500, "emoji": "🍜", "tag": "Favorit"},
    {"id": "susu", "name": "Susu UHT 1 L", "category": "Sembako", "price": 21000, "emoji": "🥛", "tag": ""},
    {"id": "kaos", "name": "Kaos Basic Unisex", "category": "Fashion", "price": 89000, "emoji": "👕", "tag": "Baru"},
    {"id": "totebag", "name": "Totebag Kanvas", "category": "Fashion", "price": 45000, "emoji": "👜", "tag": "Favorit"},
    {"id": "topi", "name": "Topi Casual", "category": "Fashion", "price": 55000, "emoji": "🧢", "tag": ""},
    {"id": "kaos-kaki", "name": "Kaos Kaki 3 Pasang", "category": "Fashion", "price": 32000, "emoji": "🧦", "tag": "Hemat"},
    {"id": "earbuds", "name": "Earbuds Bluetooth", "category": "Elektronik", "price": 189000, "emoji": "🎧", "tag": "Populer"},
    {"id": "charger", "name": "Charger USB-C 20W", "category": "Elektronik", "price": 125000, "emoji": "🔌", "tag": ""},
    {"id": "mouse", "name": "Mouse Wireless", "category": "Elektronik", "price": 99000, "emoji": "🖱️", "tag": "Baru"},
    {"id": "kabel", "name": "Kabel Data USB-C", "category": "Elektronik", "price": 39000, "emoji": "🔋", "tag": ""},
    {"id": "sabun", "name": "Sabun Mandi 450 ml", "category": "Perawatan", "price": 18000, "emoji": "🧴", "tag": ""},
    {"id": "sunscreen", "name": "Sunscreen SPF 50", "category": "Perawatan", "price": 72000, "emoji": "☀️", "tag": "Favorit"},
    {"id": "shampoo", "name": "Shampoo Daily Care", "category": "Perawatan", "price": 32000, "emoji": "🫧", "tag": ""},
    {"id": "vitamin", "name": "Vitamin C  tablet", "category": "Perawatan", "price": 28000, "emoji": "💊", "tag": ""},
]

CATEGORIES = ["Semua produk"] + list(dict.fromkeys(item["category"] for item in PRODUCTS))


def rupiah(value):
    return f"Rp {value:,.0f}".replace(",", ".")


def inject_menu_css():
    st.markdown(
        """
        <style>
        :root { --ink:#17211b; --muted:#758078; --green:#237a53; --lime:#d9f36a; --paper:#f6f8f4; }
        .stApp { background:var(--paper); color:var(--ink); }
        [data-testid="stHeader"] { background:rgba(246,248,244,.88); }
        [data-testid="stSidebar"] { background:#fff; border-right:1px solid #e8ece6; }
        [data-testid="stSidebar"] > div { padding-top:1.2rem; }
        .block-container { max-width:1500px; padding-top:2rem; padding-bottom:3rem; }
        h1,h2,h3,h4 { color:var(--ink); letter-spacing:-.035em; }
        p, label { color:#606b63; }
        .brand-lockup { display:flex; align-items:center; gap:12px; padding:8px 4px 20px; }
        .brand-mark { width:46px; height:46px; display:grid; place-items:center; border-radius:15px; background:#e8f4dc; font-size:24px; }
        .brand-name { font-size:19px; font-weight:800; color:#17211b; line-height:1.1; }
        .brand-caption { color:#829087; font-size:12px; margin-top:4px; }
        .hero-panel { background:linear-gradient(115deg,#183f32 0%,#237a53 62%,#79a94b 100%); color:white; border-radius:25px; padding:30px 34px; margin:4px 0 24px; position:relative; overflow:hidden; }
        .hero-panel:after { content:'🛍️'; position:absolute; right:7%; top:17px; font-size:100px; opacity:.19; transform:rotate(-12deg); }
        .hero-kicker { color:#d9f36a; font-size:12px; font-weight:800; letter-spacing:.14em; text-transform:uppercase; }
        .hero-title { color:white; font-size:32px; font-weight:800; line-height:1.15; margin:9px 0; max-width:620px; }
        .hero-copy { color:#e0eee5; font-size:14px; margin:0; max-width:570px; }
        .section-eyebrow { color:#7c887f; font-size:11px; font-weight:800; letter-spacing:.12em; text-transform:uppercase; }
        .product-card { min-height:178px; background:#fff; border:1px solid #e9eee7; border-radius:19px; padding:16px; margin:0 0 8px; box-shadow:0 5px 18px rgba(27,48,35,.035); }
        .product-icon { height:76px; display:grid; place-items:center; background:linear-gradient(135deg,#f3f7ef,#e7f1df); border-radius:14px; font-size:40px; margin-bottom:13px; }
        .product-name { font-size:14px; font-weight:750; color:#202a23; min-height:36px; }
        .product-category { color:#88938a; font-size:11px; margin:2px 0 8px; }
        .product-price { color:#237a53; font-size:15px; font-weight:800; }
        .product-tag { float:right; color:#587529; background:#eff7d9; border-radius:20px; padding:3px 8px; font-size:10px; font-weight:700; }
        .stat-card { background:#fff; border:1px solid #e9eee7; border-radius:18px; padding:19px 21px; min-height:112px; box-shadow:0 5px 18px rgba(27,48,35,.035); }
        .stat-label { color:#7a867d; font-size:12px; font-weight:700; }
        .stat-value { color:#19251d; font-size:24px; font-weight:800; margin-top:8px; }
        .cart-panel { background:#fff; border:1px solid #e7ece5; border-radius:20px; padding:20px; }
        .cart-total { border-top:1px solid #e9eee7; margin-top:14px; padding-top:14px; font-size:18px; font-weight:800; color:#1e754e; }
        .empty-state { background:#fff; border:1px dashed #d7dfd5; border-radius:18px; padding:32px 18px; text-align:center; color:#78847b; }
        .stButton > button { border-radius:11px; border:1px solid #dfe7dd; background:#fff; color:#226c4b; font-weight:700; min-height:40px; }
        .stButton > button:hover { border-color:#237a53; color:#185e3d; background:#f3f8ef; }
        div[data-testid="stFormSubmitButton"] > button, .stButton button[kind="primary"] { background:#237a53; color:#fff; border-color:#237a53; }
        .stTextInput input, .stNumberInput input, [data-baseweb="select"] > div { border-radius:10px !important; }
        [data-testid="stDataFrame"] { border:1px solid #e8ece6; border-radius:14px; overflow:hidden; }
        @media (max-width: 700px) { .hero-title {font-size:25px;} .hero-panel {padding:24px;} }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _get_stats(get_db_connection, user_id):
    totals = (0, 0, 0)
    conn = get_db_connection()
    if conn:
        try:
            with conn.cursor() as cur:
                cur.execute(
                    """SELECT COUNT(id_transaksi), COALESCE(SUM(jumlah), 0),
                              COALESCE(SUM(total_harga), 0)
                       FROM transaksi_penjualan WHERE user_id = %s""",
                    (user_id,),
                )
                totals = cur.fetchone() or totals
        except Exception as exc:
            st.error(f"Gagal memuat ringkasan: {exc}")
        finally:
            conn.close()
    return totals


def _render_dashboard(get_db_connection, user_id, user_name):
    st.markdown(
        f"""<div class="hero-panel"><div class="hero-kicker">KasirPro • Ringkasan toko</div>
        <div class="hero-title">Halo, {html.escape(user_name)} 👋</div>
        <p class="hero-copy">Semua yang kamu butuhkan untuk operasional toko, kini lebih rapi dalam satu tempat.</p></div>""",
        unsafe_allow_html=True,
    )
    transaksi, barang, omzet = _get_stats(get_db_connection, user_id)
    columns = st.columns(3)
    for col, label, value in zip(
        columns,
        ["Total transaksi", "Produk terjual", "Total pendapatan"],
        [f"{transaksi:,}".replace(",", "."), f"{barang:,} pcs".replace(",", "."), rupiah(omzet)],
    ):
        with col:
            st.markdown(
                f'<div class="stat-card"><div class="stat-label">{label}</div><div class="stat-value">{value}</div></div>',
                unsafe_allow_html=True,
            )
    st.markdown("### Mulai berjualan")
    st.caption("Pilih produk dari katalog untuk membuat transaksi baru dengan lebih cepat.")
    if st.button("🛒 Buka kasir dan pilih produk", type="primary", use_container_width=True):
        st.session_state["kasir_navigation"] = "Kasir / Produk"
        st.rerun()
    st.markdown("#### Produk pilihan hari ini")
    featured = PRODUCTS[:4]
    cols = st.columns(4)
    for col, product in zip(cols, featured):
        with col:
            st.markdown(
                f'<div class="product-card"><div class="product-icon">{product["emoji"]}</div>'
                f'<div class="product-name">{html.escape(product["name"])}</div>'
                f'<div class="product-category">{html.escape(product["category"])}</div>'
                f'<div class="product-price">{rupiah(product["price"])}</div></div>',
                unsafe_allow_html=True,
            )


def _render_catalog(get_db_connection, user_id, user_name):
    st.markdown('<div class="section-eyebrow">Kasir • Katalog</div>', unsafe_allow_html=True)
    st.title("Pilih produk")
    st.caption("Katalog contoh berisi 24 produk. Tambahkan item ke keranjang, lalu simpan sebagai transaksi.")

    search_col, category_col = st.columns([1.5, 1])
    with search_col:
        search = st.text_input("Cari produk", placeholder="Cari nama produk...", label_visibility="collapsed", key="product_search")
    with category_col:
        category = st.selectbox("Kategori", CATEGORIES, label_visibility="collapsed", key="product_category")

    filtered = [p for p in PRODUCTS if (category == "Semua produk" or p["category"] == category)]
    if search.strip():
        term = search.strip().lower()
        filtered = [p for p in filtered if term in p["name"].lower() or term in p["category"].lower()]

    cart = st.session_state.setdefault("kasir_cart", {})
    product_col, cart_col = st.columns([1.8, 1], gap="large")
    with product_col:
        st.markdown(f'<div class="section-eyebrow">Menampilkan {len(filtered)} produk</div>', unsafe_allow_html=True)
        if not filtered:
            st.info("Produk tidak ditemukan. Coba kata kunci atau kategori lain.")
        for start in range(0, len(filtered), 3):
            row = filtered[start : start + 3]
            cols = st.columns(3, gap="small")
            for col, product in zip(cols, row):
                with col:
                    tag = f'<span class="product-tag">{html.escape(product["tag"])}</span>' if product["tag"] else ""
                    st.markdown(
                        f'<div class="product-card"><div class="product-icon">{product["emoji"]}</div>'
                        f'<div class="product-name">{html.escape(product["name"])} {tag}</div>'
                        f'<div class="product-category">{html.escape(product["category"])}</div>'
                        f'<div class="product-price">{rupiah(product["price"])}</div></div>',
                        unsafe_allow_html=True,
                    )
                    if st.button("＋ Tambah", key=f"add_{product['id']}", use_container_width=True):
                        cart[product["id"]] = cart.get(product["id"], 0) + 1
                        st.rerun()

    with cart_col:
        st.markdown('<div class="section-eyebrow">Pesanan saat ini</div>', unsafe_allow_html=True)
        st.markdown('<div class="cart-panel">', unsafe_allow_html=True)
        st.markdown("#### 🧺 Keranjang")
        if not cart:
            st.markdown('<div class="empty-state">Keranjang masih kosong.<br><small>Tambahkan produk untuk memulai.</small></div>', unsafe_allow_html=True)
        else:
            total = 0
            product_by_id = {p["id"]: p for p in PRODUCTS}
            for product_id in list(cart):
                product = product_by_id.get(product_id)
                if not product or cart[product_id] <= 0:
                    cart.pop(product_id, None)
                    continue
                qty = cart[product_id]
                line_total = qty * product["price"]
                total += line_total
                st.markdown(f"**{product['emoji']} {product['name']}**  \n{rupiah(product['price'])} × {qty} = **{rupiah(line_total)}**")
                q1, q2, q3 = st.columns([1, 1, 2])
                with q1:
                    if st.button("−", key=f"minus_{product_id}", use_container_width=True):
                        if qty <= 1:
                            cart.pop(product_id, None)
                        else:
                            cart[product_id] = qty - 1
                        st.rerun()
                with q2:
                    if st.button("＋", key=f"plus_{product_id}", use_container_width=True):
                        cart[product_id] = qty + 1
                        st.rerun()
                with q3:
                    if st.button("Hapus", key=f"remove_{product_id}", use_container_width=True):
                        cart.pop(product_id, None)
                        st.rerun()
            st.markdown(f'<div class="cart-total">Total <span style="float:right">{rupiah(total)}</span></div>', unsafe_allow_html=True)

        if cart:
            st.markdown("#### Detail pembayaran")
            customer = st.text_input("Nama pelanggan", value="Pelanggan Umum", key="checkout_customer")
            payment = st.selectbox(
                "Metode pembayaran",
                ["Tunai / Cash", "QRIS", "Transfer Bank", "Kartu Debit / Kredit"],
                key="checkout_payment",
            )
            if st.button("Selesaikan transaksi", type="primary", use_container_width=True, key="checkout_submit"):
                if not customer.strip():
                    st.warning("Nama pelanggan perlu diisi.")
                else:
                    conn = get_db_connection()
                    if conn:
                        try:
                            with conn.cursor() as cur:
                                for product_id, qty in cart.items():
                                    product = product_by_id[product_id]
                                    cur.execute(
                                        """INSERT INTO transaksi_penjualan
                                           (user_id, tanggal, nama_pelanggan, nama_barang, kategori,
                                            harga_satuan, jumlah, total_harga, metode_pembayaran)
                                           VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                                        (user_id, date.today(), customer.strip(), product["name"],
                                         product["category"], product["price"], qty,
                                         product["price"] * qty, payment),
                                    )
                            conn.commit()
                            st.session_state["kasir_cart"] = {}
                            st.success("Transaksi berhasil disimpan!")
                            st.balloons()
                            st.rerun()
                        except Exception as exc:
                            conn.rollback()
                            st.error(f"Transaksi gagal disimpan: {exc}")
                        finally:
                            conn.close()
        st.markdown("</div>", unsafe_allow_html=True)


def _render_sales(get_db_connection, user_id, username):
    st.markdown('<div class="section-eyebrow">Laporan • Penjualan</div>', unsafe_allow_html=True)
    st.title("Riwayat transaksi")
    st.caption("Pantau dan unduh transaksi yang tercatat pada akun kasir ini.")
    conn = get_db_connection()
    if not conn:
        return
    try:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT id_transaksi, tanggal, nama_pelanggan, nama_barang, kategori,
                          harga_satuan, jumlah, total_harga, metode_pembayaran
                   FROM transaksi_penjualan WHERE user_id = %s ORDER BY id_transaksi DESC""",
                (user_id,),
            )
            rows = cur.fetchall()
    except Exception as exc:
        st.error(f"Gagal mengambil riwayat transaksi: {exc}")
        return
    finally:
        conn.close()

    if not rows:
        st.markdown('<div class="empty-state">Belum ada transaksi. Buka menu Kasir / Produk untuk mulai berjualan.</div>', unsafe_allow_html=True)
        return
    df = pd.DataFrame(rows, columns=[
        "ID Transaksi", "Tanggal", "Nama Pelanggan", "Nama Barang", "Kategori",
        "Harga Satuan (Rp)", "Jumlah (Qty)", "Total Harga (Rp)", "Metode Pembayaran",
    ])
    total_sales = df["Total Harga (Rp)"].sum()
    first, second = st.columns(2)
    first.metric("Jumlah transaksi", f"{len(df):,}".replace(",", "."))
    second.metric("Total penjualan", rupiah(total_sales))
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "ID Transaksi": st.column_config.NumberColumn(format="%d"),
            "Harga Satuan (Rp)": st.column_config.NumberColumn(format="Rp %d"),
            "Total Harga (Rp)": st.column_config.NumberColumn(format="Rp %d"),
            "Jumlah (Qty)": st.column_config.NumberColumn(format="%d pcs"),
        },
    )
    st.download_button(
        "⬇️ Unduh laporan CSV",
        data=df.to_csv(index=False).encode("utf-8-sig"),
        file_name=f"Laporan_Penjualan_{username}_{date.today():%Y%m%d}.csv",
        mime="text/csv",
    )


def render_app(get_db_connection):
    inject_menu_css()
    user_id = st.session_state.get("user_id")
    user_name = st.session_state.get("nama") or "Kasir"
    username = st.session_state.get("username") or "user"

    with st.sidebar:
        st.markdown(
            '<div class="brand-lockup"><div class="brand-mark">🛍️</div><div><div class="brand-name">KasirPro</div>'
            '<div class="brand-caption">Retail, made simple</div></div></div>',
            unsafe_allow_html=True,
        )
        st.markdown(f"**{html.escape(user_name)}**  \n<small>@{html.escape(username)}</small>", unsafe_allow_html=True)
        st.divider()
        options = ["Dashboard", "Kasir / Produk", "Riwayat transaksi"]
        default = st.session_state.pop("kasir_navigation", "Dashboard")
        selected = st.radio("MENU UTAMA", options, index=options.index(default) if default in options else 0)
        st.divider()
        st.caption("Katalog demo • 24 produk")
        if st.button("Keluar", use_container_width=True, key="sidebar_logout_btn"):
            for key in ("logged_in", "user_id", "nama", "username", "kasir_cart"):
                st.session_state[key] = False if key == "logged_in" else None
            st.rerun()

    if selected == "Dashboard":
        _render_dashboard(get_db_connection, user_id, user_name)
    elif selected == "Kasir / Produk":
        _render_catalog(get_db_connection, user_id, user_name)
    else:
        _render_sales(get_db_connection, user_id, username)
