import html
from datetime import date

import pandas as pd
import streamlit as st


CATEGORY_PHOTOS = {
    "Makanan & Minuman": "photo-1555396273-367ea4eb4db5",
    "Sembako": "photo-1542838132-92c53300491e",
    "Fashion": "photo-1489987707025-afc232f7ea0f",
    "Elektronik": "photo-1519389950473-47ba0277781c",
    "Perawatan": "photo-1584308666744-24d5c474f2ae",
}

# Foto khusus untuk produk yang perlu representasi paling akurat.
PRODUCT_PHOTOS = {
    "air-mineral": "photo-1602143407151-7111542de6e8",
    "beras": "photo-1586201375761-838650e01c8b",
    "gula": "photo-1581441363689-1f3c3c414635",
    "kopi-susu": "photo-1509042239860-f550ce710b93",
    "matcha": "photo-1515823064-d6e0c04616a7",
    "croissant": "photo-1555507036-ab1f4038808a",
    "roti-cokelat": "photo-1509440159596-0249088772ff",
    "jus-jeruk": "photo-1600271886742-f049cd451bba",
    "minyak": "photo-1474979266404-7eaacbcd87c5",
    "telur": "photo-1506976785307-8732e854ad03",
    "mi-instan": "photo-1569718212165-3a8278d5f624",
    "susu": "photo-1563636619-e9143da7973b",
    "kaos": "photo-1521572163474-6864f9cf17ab",
    "totebag": "photo-1590874103328-eac38a683ce7",
    "topi": "photo-1588850561407-ed78c282e89b",
    "kaos-kaki": "photo-1582966772680-860e372bb558",
    "earbuds": "photo-1505740420928-5e560c06d30e",
    "charger": "photo-1583863788434-e58a66b1b0b6",
    "mouse": "photo-1527814050087-3793815479db",
    "kabel": "photo-1591290619762-c588f8c2f01e",
    "sabun": "photo-1608248543803-ba4f8c70ae0b",
    "sunscreen": "photo-1556229010-6c3f2c9ca5f8",
    "shampoo": "photo-1522338242992-e1a54906a8da",
    "vitamin": "photo-1571781926291-c477ebfd024b",
}

PRODUCTS = [
    ("kopi-susu", "Kopi Susu Gula Aren", "Makanan & Minuman", 18000, "Favorit"),
    ("matcha", "Matcha Latte", "Makanan & Minuman", 22000, "Baru"),
    ("croissant", "Croissant Butter", "Makanan & Minuman", 16000, "Best seller"),
    ("roti-cokelat", "Roti Cokelat", "Makanan & Minuman", 12000, ""),
    ("air-mineral", "Air Mineral 600 ml", "Makanan & Minuman", 5000, ""),
    ("jus-jeruk", "Jus Jeruk Segar", "Makanan & Minuman", 15000, "Segar"),
    ("beras", "Beras Premium 5 kg", "Sembako", 76000, "Hemat"),
    ("minyak", "Minyak Goreng 1 L", "Sembako", 18500, ""),
    ("gula", "Gula Pasir 1 kg", "Sembako", 17000, ""),
    ("telur", "Telur Ayam 1 kg", "Sembako", 29500, ""),
    ("mi-instan", "Mi Instan Goreng", "Sembako", 3500, "Favorit"),
    ("susu", "Susu UHT 1 L", "Sembako", 21000, ""),
    ("kaos", "Kaos Basic Unisex", "Fashion", 89000, "Baru"),
    ("totebag", "Totebag Kanvas", "Fashion", 45000, "Favorit"),
    ("topi", "Topi Casual", "Fashion", 55000, ""),
    ("kaos-kaki", "Kaos Kaki 3 Pasang", "Fashion", 32000, "Hemat"),
    ("earbuds", "Earbuds Bluetooth", "Elektronik", 189000, "Populer"),
    ("charger", "Charger USB-C 20W", "Elektronik", 125000, ""),
    ("mouse", "Mouse Wireless", "Elektronik", 99000, "Baru"),
    ("kabel", "Kabel Data USB-C", "Elektronik", 39000, ""),
    ("sabun", "Sabun Mandi 450 ml", "Perawatan", 18000, ""),
    ("sunscreen", "Sunscreen SPF 50", "Perawatan", 72000, "Favorit"),
    ("shampoo", "Shampoo Daily Care", "Perawatan", 32000, ""),
    ("vitamin", "Vitamin C Tablet", "Perawatan", 28000, ""),
]

PRODUCT_BY_ID = {
    row[0]: {"id": row[0], "name": row[1], "category": row[2], "price": row[3], "tag": row[4]}
    for row in PRODUCTS
}
CATEGORIES = ["Semua produk"] + list(dict.fromkeys(row[2] for row in PRODUCTS))


def rupiah(value):
    return f"Rp {value:,.0f}".replace(",", ".")


def image_url(photo_id, width=900):
    return f"https://images.unsplash.com/{photo_id}?auto=format&fit=crop&w={width}&q=90"


def inject_menu_css():
    dark = st.session_state.get("dark_mode", False)
    palette = (
        "--ink:#edf3ee;--muted:#a6b3a9;--paper:#111814;--surface:#1b251e;--surface2:#202c24;--line:#2d3b31;--subtle:#c2cec4;--green:#77d6a0;--soft:#243b2d;--tag:#354522;"
        if dark else
        "--ink:#17211b;--muted:#758078;--paper:#f6f8f4;--surface:#fff;--surface2:#f3f7ef;--line:#e6ece4;--subtle:#606b63;--green:#237a53;--soft:#e8f4dc;--tag:#eff7d9;"
    )
    st.markdown(f"""
    <style>
      :root {{{palette}}}
      .stApp{{background:var(--paper)!important;color:var(--ink)!important;transition:background .45s ease,color .4s ease}}
      [data-testid="stHeader"]{{background:var(--paper)!important}}
      [data-testid="stSidebar"]{{background:var(--surface)!important;border-right:1px solid var(--line)!important}}
      .block-container{{max-width:1500px;padding-top:2rem;padding-bottom:3rem}}
      h1,h2,h3,h4{{color:var(--ink)!important;letter-spacing:-.03em}}
      p,label,[data-testid="stCaptionContainer"]{{color:var(--subtle)!important}}
      .brand-lockup{{display:flex;align-items:center;gap:12px;padding:8px 4px 20px}}
      .brand-mark{{width:46px;height:46px;display:grid;place-items:center;border-radius:15px;background:var(--soft);font-size:24px}}
      .brand-name{{font-size:19px;font-weight:800;color:var(--ink)}}.brand-caption{{color:var(--muted);font-size:12px}}
      .cinema{{height:230px;position:relative;overflow:hidden;border-radius:24px;margin:4px 0 24px;background:#183f32;box-shadow:0 12px 35px rgba(0,0,0,.2)}}
      .cinema img{{width:100%;height:100%;object-fit:cover;display:block;filter:brightness(.52);animation:cinema-pan 18s ease-in-out infinite alternate;transform:scale(1.04)}}
      .cinema:after{{content:"";position:absolute;inset:0;background:linear-gradient(100deg,rgba(8,20,14,.78),rgba(8,20,14,.16) 85%);pointer-events:none}}
      .cinema-copy{{position:absolute;z-index:1;inset:0;display:flex;flex-direction:column;justify-content:center;padding:30px 36px;animation:copy-in .8s ease both}}
      .cinema-copy h1{{color:#fff!important;font-size:32px;margin:8px 0}}.cinema-copy p{{color:#f0f4ef!important;margin:0;max-width:600px}}
      .kicker{{color:#d9f36a;font-size:11px;font-weight:800;letter-spacing:.15em}}
      @keyframes cinema-pan{{from{{transform:scale(1.04) translateX(-1%)}}to{{transform:scale(1.13) translateX(1%)}}}}
      @keyframes copy-in{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:translateY(0)}}}}
      .section-eyebrow{{color:var(--muted);font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase}}
      .product-card{{overflow:hidden;min-height:245px;background:var(--surface);border:1px solid var(--line);border-radius:18px;margin-bottom:8px;box-shadow:0 5px 18px rgba(0,0,0,.07);transition:transform .25s ease,box-shadow .25s ease}}
      .product-card:hover{{transform:translateY(-4px);box-shadow:0 14px 30px rgba(0,0,0,.16)}}
      .product-photo{{height:140px;width:100%;object-fit:cover;display:block;background:var(--surface2)}}
      .product-info{{padding:12px 14px 14px}}.product-name{{font-size:14px;font-weight:800;color:var(--ink);min-height:38px;line-height:1.35}}
      .product-category{{font-size:11px;color:var(--muted);margin:3px 0 7px}}.product-price{{font-size:15px;font-weight:800;color:var(--green)}}
      .product-tag{{float:right;color:var(--green);background:var(--tag);border-radius:20px;padding:3px 7px;font-size:9px;font-weight:700}}
      .stat-card,.cart-panel,.empty-state,[data-testid="stMetric"]{{background:var(--surface);border:1px solid var(--line);border-radius:18px}}
      .stat-card{{padding:19px 21px;min-height:112px}}.stat-label{{color:var(--muted);font-size:12px;font-weight:700}}.stat-value{{color:var(--ink);font-size:24px;font-weight:800;margin-top:8px}}
      .cart-panel{{padding:20px}}.cart-total{{border-top:1px solid var(--line);margin-top:14px;padding-top:14px;font-size:18px;font-weight:800;color:var(--green)}}
      .empty-state{{border-style:dashed;padding:32px 18px;text-align:center;color:var(--muted)}}
      .stButton>button{{border-radius:11px;border:1px solid var(--line);background:var(--surface);color:var(--green);font-weight:700;min-height:40px;transition:all .25s ease}}
      .stButton>button:hover{{border-color:var(--green);background:var(--surface2);transform:translateY(-1px)}}
      .stButton button[kind="primary"]{{background:#237a53;color:white;border-color:#237a53}}
      .stTextInput input,.stNumberInput input,[data-baseweb="select"]>div{{border-radius:10px!important;background:var(--surface)!important;color:var(--ink)!important;border-color:var(--line)!important}}
      [data-testid="stDataFrame"]{{border:1px solid var(--line);border-radius:14px;overflow:hidden}}
      [data-testid="stMetricLabel"],[data-testid="stMetricValue"]{{color:var(--ink)!important}}
      @media(max-width:700px){{.cinema{{height:190px}}.cinema-copy{{padding:22px}}.cinema-copy h1{{font-size:25px}}}}
      @media(prefers-reduced-motion:reduce){{*,*::before,*::after{{animation-duration:.01ms!important;transition-duration:.01ms!important}}}}
    </style>""", unsafe_allow_html=True)


def inject_quick_actions_css():
    st.markdown("""
    <style>
      .quick-actions-wrap [data-testid="stHorizontalBlock"] {
        display:grid !important;
        grid-template-columns:repeat(4,minmax(0,1fr));
        gap:clamp(10px,2vw,24px);
        align-items:stretch;
      }
      .quick-actions-wrap [data-testid="column"] { width:100% !important; min-width:0 !important; }
      .quick-actions-wrap .stButton { height:100%; }
      .quick-actions-wrap .stButton > button {
        width:100%; min-height:130px; height:100%; padding:16px 10px;
        display:flex; flex-direction:column; justify-content:center; align-items:center; gap:9px;
        color:#fff !important; border:1px solid rgba(255,255,255,.18) !important;
        border-radius:14px !important; font-size:16px; font-weight:700;
        background:linear-gradient(145deg,#022c43,#053f5e) !important;
        box-shadow:0 10px 25px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.12) !important;
        transform-style:preserve-3d;
        transition:transform .4s cubic-bezier(.18,.9,.32,1),box-shadow .3s,filter .3s !important;
      }
      .quick-actions-wrap [data-testid="column"]:nth-child(2) .stButton > button { background:linear-gradient(145deg,#24104f,#3a0ca3) !important; }
      .quick-actions-wrap [data-testid="column"]:nth-child(3) .stButton > button { background:linear-gradient(145deg,#5a3d00,#f59e0b) !important; }
      .quick-actions-wrap [data-testid="column"]:nth-child(4) .stButton > button { background:linear-gradient(145deg,#004d40,#10b981) !important; }
      .quick-actions-wrap .stButton > button:hover {
        transform:rotateX(8deg) rotateY(-6deg) translateY(-5px) !important;
        box-shadow:0 16px 30px rgba(0,0,0,.45),0 0 18px rgba(6,182,212,.24) !important;
        filter:brightness(1.12);
      }
      .quick-actions-wrap [data-testid="column"]:nth-child(2) .stButton > button:hover { box-shadow:0 16px 30px rgba(0,0,0,.45),0 0 18px rgba(124,58,237,.35) !important; }
      .quick-actions-wrap [data-testid="column"]:nth-child(3) .stButton > button:hover { box-shadow:0 16px 30px rgba(0,0,0,.45),0 0 18px rgba(245,158,11,.35) !important; }
      .quick-actions-wrap [data-testid="column"]:nth-child(4) .stButton > button:hover { box-shadow:0 16px 30px rgba(0,0,0,.45),0 0 18px rgba(16,185,129,.35) !important; }
      .quick-actions-wrap .stButton > button:active { transform:translateY(2px) scale(.97) !important; }
      .quick-actions-wrap .stButton > button:focus-visible { outline:3px solid rgba(255,255,255,.85) !important; outline-offset:3px; }
      @media(max-width:760px) {
        .quick-actions-wrap [data-testid="stHorizontalBlock"] { grid-template-columns:repeat(2,minmax(0,1fr)); }
        .quick-actions-wrap .stButton > button { min-height:112px; }
      }
      @media(max-width:360px) {
        .quick-actions-wrap [data-testid="stHorizontalBlock"] { grid-template-columns:1fr; }
        .quick-actions-wrap .stButton > button { min-height:88px; }
      }
      @media(prefers-reduced-motion:reduce) {
        .quick-actions-wrap .stButton > button { transition:none !important; }
      }
    </style>
    """, unsafe_allow_html=True)


def render_quick_actions():
    inject_quick_actions_css()
    st.markdown("#### Akses cepat")
    st.markdown('<div class="quick-actions-wrap">', unsafe_allow_html=True)
    columns = st.columns(4, gap="small")
    actions = (
        ("▶️", "Start", "Kasir / Produk"),
        ("⭐", "Favorite", "Dashboard"),
        ("✓", "Confirm", "Riwayat transaksi"),
        ("⚙️", "Settings", None),
    )
    for column, (icon, label, destination) in zip(columns, actions):
        with column:
            if st.button(f"{icon}\n{label}", key=f"quick_action_{label.lower()}", use_container_width=True):
                if destination:
                    st.session_state["kasir_navigation"] = destination
                else:
                    st.session_state["dark_mode"] = not st.session_state.get("dark_mode", True)
                st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)


def photo_banner(photo_id, kicker, title, copy):
    st.markdown(
        f'<div class="cinema"><img src="{image_url(photo_id, 1400)}" alt="{html.escape(title)}">'
        f'<div class="cinema-copy"><div class="kicker">{html.escape(kicker)}</div>'
        f'<h1>{html.escape(title)}</h1><p>{html.escape(copy)}</p></div></div>',
        unsafe_allow_html=True,
    )


def product_card(product, show_tag=True):
    specific = PRODUCT_PHOTOS.get(product["id"])
    category_photo = CATEGORY_PHOTOS[product["category"]]
    photo = image_url(specific or category_photo, 900)
    fallback = image_url(category_photo, 900)
    tag = f'<span class="product-tag">{html.escape(product["tag"])}</span>' if show_tag and product["tag"] else ""
    return (
        f'<div class="product-card"><img class="product-photo" src="{photo}" '
        f'onerror="this.onerror=null;this.src=\'{fallback}\'" '
        f'alt="{html.escape(product["name"])}" loading="lazy">'
        f'<div class="product-info"><div class="product-name">{html.escape(product["name"])} {tag}</div>'
        f'<div class="product-category">{html.escape(product["category"])}</div>'
        f'<div class="product-price">{rupiah(product["price"])}</div></div></div>'
    )


def get_stats(get_db_connection, user_id):
    totals = (0, 0, 0)
    conn = get_db_connection()
    if conn:
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT COUNT(id_transaksi), COALESCE(SUM(jumlah),0), COALESCE(SUM(total_harga),0) FROM transaksi_penjualan WHERE user_id=%s", (user_id,))
                totals = cur.fetchone() or totals
        except Exception as exc:
            st.error(f"Gagal memuat ringkasan: {exc}")
        finally:
            conn.close()
    return totals


def render_dashboard(get_db_connection, user_id, user_name):
    photo_banner("photo-1556740738-b6a63e27c4df", "KASIRPRO • RINGKASAN TOKO", f"Halo, {user_name} 👋", "Semua yang kamu butuhkan untuk operasional toko, kini lebih rapi dalam satu tempat.")
    transaksi, barang, omzet = get_stats(get_db_connection, user_id)
    for col, label, value in zip(st.columns(3), ["Total transaksi", "Produk terjual", "Total pendapatan"], [f"{transaksi:,}".replace(",", "."), f"{barang:,} pcs".replace(",", "."), rupiah(omzet)]):
        with col:
            st.markdown(f'<div class="stat-card"><div class="stat-label">{label}</div><div class="stat-value">{value}</div></div>', unsafe_allow_html=True)
    st.markdown("### Mulai berjualan")
    st.caption("Pilih produk dari katalog untuk membuat transaksi baru dengan lebih cepat.")
    if st.button("🛒 Buka kasir dan pilih produk", type="primary", use_container_width=True):
        st.session_state["kasir_navigation"] = "Kasir / Produk"
        st.rerun()
    render_quick_actions()
    st.markdown("#### Produk pilihan hari ini")
    for col, row in zip(st.columns(4), PRODUCTS[:4]):
        with col:
            st.markdown(product_card(PRODUCT_BY_ID[row[0]], False), unsafe_allow_html=True)


def render_catalog(get_db_connection, user_id):
    photo_banner("photo-1542838132-92c53300491e", "KASIR • KATALOG PRODUK", "Pilih produk", "Temukan produk favorit pelanggan dan tambahkan langsung ke keranjang belanja.")
    st.caption("Foto produk telah disesuaikan satu per satu berdasarkan nama dan kategori.")
    search_col, category_col = st.columns([1.5, 1])
    with search_col:
        search = st.text_input("Cari produk", placeholder="Cari nama produk...", label_visibility="collapsed", key="product_search")
    with category_col:
        category = st.selectbox("Kategori", CATEGORIES, label_visibility="collapsed", key="product_category")

    filtered = [PRODUCT_BY_ID[row[0]] for row in PRODUCTS if category == "Semua produk" or row[2] == category]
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
            for col, product in zip(st.columns(3, gap="small"), filtered[start:start+3]):
                with col:
                    st.markdown(product_card(product), unsafe_allow_html=True)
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
            for product_id in list(cart):
                product = PRODUCT_BY_ID.get(product_id)
                if not product or cart[product_id] <= 0:
                    cart.pop(product_id, None)
                    continue
                qty = cart[product_id]
                line_total = qty * product["price"]
                total += line_total
                st.markdown(f"**{product['name']}**  \n{rupiah(product['price'])} × {qty} = **{rupiah(line_total)}**")
                a, b, c = st.columns([1, 1, 2])
                with a:
                    if st.button("−", key=f"minus_{product_id}", use_container_width=True):
                        if qty <= 1:
                            cart.pop(product_id, None)
                        else:
                            cart[product_id] = qty - 1
                        st.rerun()
                with b:
                    if st.button("＋", key=f"plus_{product_id}", use_container_width=True):
                        cart[product_id] = qty + 1
                        st.rerun()
                with c:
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
                                    p = PRODUCT_BY_ID[product_id]
                                    cur.execute("INSERT INTO transaksi_penjualan (user_id,tanggal,nama_pelanggan,nama_barang,kategori,harga_satuan,jumlah,total_harga,metode_pembayaran) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)", (user_id, date.today(), customer, p["name"], p["category"], p["price"], qty, qty * p["price"], payment))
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


def render_sales(get_db_connection, user_id, username):
    photo_banner("photo-1551836022-d5d88e9218df", "LAPORAN • PENJUALAN", "Riwayat transaksi", "Pantau performa penjualan dan unduh laporan toko kapan saja.")
    conn = get_db_connection()
    if not conn:
        return
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id_transaksi,tanggal,nama_pelanggan,nama_barang,kategori,harga_satuan,jumlah,total_harga,metode_pembayaran FROM transaksi_penjualan WHERE user_id=%s ORDER BY id_transaksi DESC", (user_id,))
            rows = cur.fetchall()
    except Exception as exc:
        st.error(f"Gagal mengambil riwayat transaksi: {exc}")
        return
    finally:
        conn.close()
    if not rows:
        st.markdown('<div class="empty-state">Belum ada transaksi. Buka menu Kasir / Produk untuk mulai berjualan.</div>', unsafe_allow_html=True)
        return
    df = pd.DataFrame(rows, columns=["ID Transaksi", "Tanggal", "Nama Pelanggan", "Nama Barang", "Kategori", "Harga Satuan (Rp)", "Jumlah (Qty)", "Total Harga (Rp)", "Metode Pembayaran"])
    first, second = st.columns(2)
    first.metric("Jumlah transaksi", f"{len(df):,}".replace(",", "."))
    second.metric("Total penjualan", rupiah(df["Total Harga (Rp)"].sum()))
    st.dataframe(df, use_container_width=True, hide_index=True, column_config={"ID Transaksi": st.column_config.NumberColumn(format="%d")})
    st.download_button("⬇️ Unduh laporan CSV", data=df.to_csv(index=False).encode("utf-8-sig"), file_name=f"Laporan_Penjualan_{username}_{date.today():%Y%m%d}.csv", mime="text/csv")


def render_app(get_db_connection):
    inject_menu_css()
    user_id = st.session_state.get("user_id")
    user_name = st.session_state.get("nama") or "Kasir"
    username = st.session_state.get("username") or "user"
    with st.sidebar:
        st.markdown('<div class="brand-lockup"><div class="brand-mark">🛍️</div><div><div class="brand-name">KasirPro</div><div class="brand-caption">Retail, made simple</div></div></div>', unsafe_allow_html=True)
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
        render_dashboard(get_db_connection, user_id, user_name)
    elif selected == "Kasir / Produk":
        render_catalog(get_db_connection, user_id)
    else:
        render_sales(get_db_connection, user_id, username)
