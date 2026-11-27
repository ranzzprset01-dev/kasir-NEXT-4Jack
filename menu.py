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
    {"id": "vitamin", "name": "Vitamin C Tablet", "category": "Perawatan", "price": 28000, "emoji": "💊", "tag": ""},
]

# Foto produk asli dari Unsplash, dipilih berdasarkan jenis produk.
PRODUCT_IMAGES = {
    "kopi-susu": "photo-1509042239860-f550ce710b93", "matcha": "photo-1515823064-d6e0c04616a7",
    "croissant": "photo-1555507036-ab1f4038808a", "roti-cokelat": "photo-1509440159596-0249088772ff",
    "air-mineral": "photo-1523362628745-0c100150b1d0", "jus-jeruk": "photo-1611080626919-7cf5a9dbab5b",
    "beras": "photo-1586201375761-838650e01c8b", "minyak": "photo-1474979266404-7eaacbcd87c5",
    "gula": "photo-1581441363689-1f3c3c414635", "telur": "photo-1506976785307-8732e854ad03",
    "mi-instan": "photo-1569718212165-3a8278d5f624", "susu": "photo-1563636619-e9143da7973b",
    "kaos": "photo-1521572163474-6864f9cf17ab", "totebag": "photo-1590874103328-eac38a683ce7",
    "topi": "photo-1588850561407-ed78c282e89b", "kaos-kaki": "photo-1582966772680-860e372bb558",
    "earbuds": "photo-1505740420928-5e560c06d30e", "charger": "photo-1519389950473-47ba0277781c",
    "mouse": "photo-1527814050087-3793815479db", "kabel": "photo-1519389950473-47ba0277781c",
    "sabun": "photo-1608248543803-ba4f8c70ae0b", "sunscreen": "photo-1556229010-6c3f2c9ca5f8",
    "shampoo": "photo-1608248543803-ba4f8c70ae0b", "vitamin": "photo-1571781926291-c477ebfd024b",
}
PHOTO_URL = "https://images.unsplash.com/{photo}?auto=format&fit=crop&w=800&q=85"
CATEGORIES = ["Semua produk"] + list(dict.fromkeys(item["category"] for item in PRODUCTS))


def rupiah(value):
    return f"Rp {value:,.0f}".replace(",", ".")


def photo_url(photo_id, width=1400):
    return f"https://images.unsplash.com/{photo_id}?auto=format&fit=crop&w={width}&q=85"


def inject_menu_css():
    dark = st.session_state.get("dark_mode", False)
    if dark:
        colors = """
        --ink:#edf3ee; --muted:#a6b3a9; --paper:#111814; --surface:#1b251e; --surface2:#202c24;
        --line:#2d3b31; --subtle:#c2cec4; --green:#77d6a0; --soft-green:#243b2d; --tag-bg:#354522;
        """
    else:
        colors = """
        --ink:#17211b; --muted:#758078; --paper:#f6f8f4; --surface:#ffffff; --surface2:#f3f7ef;
        --line:#e6ece4; --subtle:#606b63; --green:#237a53; --soft-green:#e8f4dc; --tag-bg:#eff7d9;
        """
    st.markdown(
        f"""
        <style>
        :root {{ {colors} }}
        .stApp {{ background:var(--paper) !important; color:var(--ink) !important; transition:background .45s ease,color .4s ease; }}
        [data-testid="stHeader"] {{ background:var(--paper) !important; }}
        [data-testid="stSidebar"] {{ background:var(--surface) !important; border-right:1px solid var(--line) !important; }}
        [data-testid="stSidebar"] > div {{ padding-top:1.2rem; }}
        .block-container {{ max-width:1500px; padding-top:2rem; padding-bottom:3rem; }}
        h1,h2,h3,h4 {{ color:var(--ink) !important; letter-spacing:-.035em; }}
        p,label,[data-testid="stCaptionContainer"] {{ color:var(--subtle) !important; }}
        [data-testid="stMarkdownContainer"] {{ color:var(--ink); }}
        .brand-lockup {{ display:flex; align-items:center; gap:12px; padding:8px 4px 20px; }}
        .brand-mark {{ width:46px; height:46px; display:grid; place-items:center; border-radius:15px; background:var(--soft-green); font-size:24px; }}
        .brand-name {{ font-size:19px; font-weight:800; color:var(--ink); line-height:1.1; }}
        .brand-caption {{ color:var(--muted); font-size:12px; margin-top:4px; }}
        .photo-banner {{ height:230px; position:relative; overflow:hidden; border-radius:24px; margin:4px 0 24px; background:#183f32; box-shadow:0 12px 35px rgba(0,0,0,.18); }}
        .photo-banner img {{ width:100%; height:100%; object-fit:cover; display:block; filter:brightness(.58); transition:transform .7s ease,filter .5s ease; }}
        .photo-banner:hover img {{ transform:scale(1.035); filter:brightness(.68); }}
        .photo-banner-content {{ position:absolute; inset:0; display:flex; flex-direction:column; justify-content:center; padding:28px 34px; color:white; }}
        .photo-banner-content h1 {{ color:white !important; font-size:32px; margin:8px 0; }}
        .photo-banner-content p {{ color:#f0f4ef !important; margin:0; max-width:620px; }}
        .banner-kicker {{ color:#d9f36a; font-size:11px; font-weight:800; letter-spacing:.15em; text-transform:uppercase; }}
        .section-eyebrow {{ color:var(--muted); font-size:11px; font-weight:800; letter-spacing:.12em; text-transform:uppercase; }}
        .product-card {{ min-height:235px; overflow:hidden; background:var(--surface); border:1px solid var(--line); border-radius:18px; margin:0 0 8px; box-shadow:0 5px 18px rgba(0,0,0,.06); transition:transform .25s ease,box-shadow .3s ease,background .4s ease; }}
        .product-card:hover {{ transform:translateY(-4px); box-shadow:0 14px 30px rgba(0,0,0,.15); }}
        .product-photo {{ width:100%; height:126px; object-fit:cover; display:block; background:var(--surface2); }}
        .product-info {{ padding:12px 14px 14px; }}
        .product-name {{ font-size:13px; font-weight:750; color:var(--ink); min-height:34px; line-height:1.35; }}
        .product-category {{ color:var(--muted); font-size:10px; margin:3px 0 7px; }}
        .product-price {{ color:var(--green); font-size:14px; font-weight:800; }}
        .product-tag {{ float:right; color:var(--green); background:var(--tag-bg); border-radius:20px; padding:3px 7px; font-size:9px; font-weight:700; }}
        .stat-card,.cart-panel,.empty-state {{ background:var(--surface); border:1px solid var(--line); border-radius:18px; transition:background .4s ease,border-color .4s ease; }}
        .stat-card {{ padding:19px 21px; min-height:112px; box-shadow:0 5px 18px rgba(0,0,0,.05); }}
        .stat-label {{ color:var(--muted); font-size:12px; font-weight:700; }}
        .stat-value {{ color:var(--ink); font-size:24px; font-weight:800; margin-top:8px; }}
        .cart-panel {{ padding:20px; }}
        .cart-total {{ border-top:1px solid var(--line); margin-top:14px; padding-top:14px; font-size:18px; font-weight:800; color:var(--green); }}
        .empty-state {{ border-style:dashed; padding:32px 18px; text-align:center; color:var(--muted); }}
        .stButton > button {{ border-radius:11px; border:1px solid var(--line); background:var(--surface); color:var(--green); font-weight:700; min-height:40px; transition:all .25s ease; }}
        .stButton > button:hover {{ border-color:var(--green); color:var(--green); background:var(--surface2); transform:translateY(-1px); }}
        div[data-testid="stFormSubmitButton"] > button,.stButton button[kind="primary"] {{ background:#237a53; color:#fff; border-color:#237a53; }}
        .stTextInput input,.stNumberInput input,[data-baseweb="select"] > div {{ border-radius:10px !important; background:var(--surface) !important; color:var(--ink) !important; border-color:var(--line) !important; }}
        [data-testid="stDataFrame"] {{ border:1px solid var(--line); border-radius:14px; overflow:hidden; }}
        [data-testid="stMetric"] {{ background:var(--surface); border:1px solid var(--line); padding:16px; border-radius:14px; }}
        [data-testid="stMetricLabel"],[data-testid="stMetricValue"] {{ color:var(--ink) !important; }}
        @media (max-width:700px) {{ .photo-banner {{height:190px}} .photo-banner-content h1 {{font-size:25px}} .photo-banner-content {{padding:22px}} }}
        @media (prefers-reduced-motion:reduce) {{ *,*::before,*::after {{transition-duration:.01ms !important;}} }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def _photo_banner(photo_id, kicker, title, copy):
    st.markdown(
        f'<div class="photo-banner"><img src="{photo_url(photo_id)}" alt="{html.escape(title)}">'
        f'<div class="photo-banner-content"><div class="banner-kicker">{html.escape(kicker)}</div>'
        f'<h1>{html.escape(title)}</h1><p>{html.escape(copy)}</p></div></div>',
        unsafe_allow_html=True,
    )


def _product_card(product, show_tag=True):
    tag = f'<span class="product-tag">{html.escape(product["tag"])}</span>' if show_tag and product["tag"] else ""
    image = photo_url(PRODUCT_IMAGES[product["id"]], 700)
    return (
        f'<div class="product-card"><img class="product-photo" src="{image}" '
        f'alt="Foto {html.escape(product["name"])}" loading="lazy">'
        f'<div class="product-info"><div class="product-name">{html.escape(product["name"])} {tag}</div>'
        f'<div class="product-category">{html.escape(product["category"])}</div>'
        f'<div class="product-price">{rupiah(product["price"])}</div></div></div>'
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
    _photo_banner(
        "photo-1556740738-b6a63e27c4df", "KASIRPRO • RINGKASAN TOKO",
        f"Halo, {user_name} 👋", "Semua yang kamu butuhkan untuk operasional toko, kini lebih rapi dalam satu tempat.",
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
    cols = st.columns(4)
    for col, product in zip(cols, PRODUCTS[:4]):
        with col:
            st.markdown(_product_card(product, show_tag=False), unsafe_allow_html=True)


def _render_catalog(get_db_connection, user_id, user_name):
    _photo_banner(
        "photo-1542838132-92c53300491e", "KASIR • KATALOG PRODUK",
        "Pilih produk", "Temukan produk favorit pelanggan dan tambahkan langsung ke keranjang belanja.",
    )
    st.caption("Katalog contoh berisi 24 produk. Tambahkan item ke keranjang, lalu simpan sebagai transaksi.")
    search_col, category_col = st.columns([1.5, 1])
    with search_col:
        search = st.text_input("Cari produk", placeholder="Cari nama produk...", label_visibility="collapsed", key="product_search")
    with category_col:
        category = st.selectbox("Kategori", CATEGORIES, label_visibility="collapsed", key="product_category")

    filtered = [p for p in PRODUCTS if category == "Semua produk" or p["category"] == category]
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
            cols = st.columns(3, gap="small")
            for col, product in zip(cols, filtered[start : start + 3]):
                with col:
                    st.markdown(_product_card(product), unsafe_allow_html=True)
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
            payment = st.selectbox("Metode pembayaran", ["Tunai / Cash", "QRIS", "Transfer Bank", "Kartu Debit / Kredit"], key="checkout_payment")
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
    _photo_banner(
        "photo-1551836022-d5d88e9218df", "LAPORAN • PENJUALAN",
        "Riwayat transaksi", "Pantau performa penjualan dan unduh laporan toko kapan saja.",
    )
    st.caption("Transaksi yang ditampilkan hanya berasal dari akun kasir ini.")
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
    first, second = st.columns(2)
    first.metric("Jumlah transaksi", f"{len(df):,}".replace(",", "."))
    second.metric("Total penjualan", rupiah(df["Total Harga (Rp)"].sum()))
    st.dataframe(
        df, use_container_width=True, hide_index=True,
        column_config={
            "ID Transaksi": st.column_config.NumberColumn(format="%d"),
            "Harga Satuan (Rp)": st.column_config.NumberColumn(format="Rp %d"),
            "Total Harga (Rp)": st.column_config.NumberColumn(format="Rp %d"),
            "Jumlah (Qty)": st.column_config.NumberColumn(format="%d pcs"),
        },
    )
    st.download_button(
        "⬇️ Unduh laporan CSV", data=df.to_csv(index=False).encode("utf-8-sig"),
        file_name=f"Laporan_Penjualan_{username}_{date.today():%Y%m%d}.csv", mime="text/csv",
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
