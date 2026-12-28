import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Personal Finance Tracker",
    page_icon="💰",
    layout="centered"
)

st.markdown("""
<style>
    .main {max-width: 850px; padding-top: 2rem;}
    .hero {
        padding: 1.5rem;
        border-radius: 18px;
        background: linear-gradient(120deg, #12372A, #436850);
        color: white;
        margin-bottom: 1.2rem;
    }
    .hero h1 {color: white; margin-bottom: .3rem;}
    .hero p {color: #e8f1eb; margin: 0;}
    div[data-testid="stMetric"] {
        background: #f3f7f4;
        border: 1px solid #dce8df;
        padding: 15px;
        border-radius: 14px;
    }
    .status {
        padding: 1rem;
        border-radius: 12px;
        background: #eef6f0;
        border-left: 5px solid #2e7d32;
    }
    .warning {
        padding: 1rem;
        border-radius: 12px;
        background: #fff4e5;
        border-left: 5px solid #e69500;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>💰 Personal Finance Tracker</h1>
    <p>Kelola pemasukan, pantau pengeluaran, dan rencanakan tabunganmu.</p>
</div>
""", unsafe_allow_html=True)

st.subheader("👤 Informasi pengguna")
nama = st.text_input("Nama", placeholder="Masukkan nama kamu")

st.subheader("💵 Pemasukan")
pemasukan = st.number_input(
    "Pemasukan bulanan (Rp)",
    min_value=0,
    value=0,
    step=50000,
    format="%d"
)

st.subheader("🧾 Pengeluaran bulanan")
col1, col2 = st.columns(2)

with col1:
    makanan = st.number_input("🍽️ Makanan (Rp)", min_value=0, value=0, step=10000)
    transportasi = st.number_input("🚌 Transportasi (Rp)", min_value=0, value=0, step=10000)

with col2:
    kesehatan = st.number_input("🩺 Kesehatan (Rp)", min_value=0, value=0, step=10000)
    keinginan = st.number_input("🛍️ Keinginan (Rp)", min_value=0, value=0, step=10000)

if st.button("Hitung keuangan", type="primary", use_container_width=True):
    total_pengeluaran = makanan + transportasi + kesehatan + keinginan
    sisa_uang = pemasukan - total_pengeluaran

    if pemasukan > 0:
        persen_tabung = max(sisa_uang, 0) / pemasukan * 100
        persen_pengeluaran = total_pengeluaran / pemasukan * 100
    else:
        persen_tabung = 0
        persen_pengeluaran = 0

    st.divider()
    st.subheader(f"📊 Hasil keuangan {nama.strip() or 'kamu'}")

    m1, m2, m3 = st.columns(3)
    m1.metric("Pemasukan", f"Rp {pemasukan:,.0f}".replace(",", "."))
    m2.metric("Pengeluaran", f"Rp {total_pengeluaran:,.0f}".replace(",", "."))
    m3.metric("Sisa uang", f"Rp {sisa_uang:,.0f}".replace(",", "."))

    if sisa_uang >= 0:
        st.markdown(
            '<div class="status">✅ <b>Kondisi keuangan aman!</b><br>'
            'Pengeluaranmu tidak melebihi pemasukan. Tetap pantau pengeluaran dan sisihkan uang untuk tabungan.</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            '<div class="warning">⚠️ <b>Perlu evaluasi!</b><br>'
            'Pengeluaranmu melebihi pemasukan. Coba tinjau kembali kebutuhan dan pengeluaran yang bisa dikurangi.</div>',
            unsafe_allow_html=True
        )

    st.subheader("📈 Ringkasan pengeluaran")
    rincian = pd.DataFrame({
        "Kategori": ["Makanan", "Transportasi", "Kesehatan", "Keinginan"],
        "Jumlah (Rp)": [makanan, transportasi, kesehatan, keinginan]
    })
    st.bar_chart(rincian.set_index("Kategori"))

    c1, c2 = st.columns(2)
    c1.metric("Persentase pengeluaran", f"{persen_pengeluaran:.1f}%")
    c2.metric("Potensi tabungan", f"{persen_tabung:.1f}%")

    st.caption("Catatan: Potensi tabungan dihitung dari sisa uang positif dibandingkan pemasukan.")
    csv = rincian.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Unduh rincian pengeluaran (CSV)",
        data=csv,
        file_name="rincian_keuangan.csv",
        mime="text/csv",
        use_container_width=True
    )

st.divider()
st.caption("Personal Finance Tracker • Catat keuanganmu dengan lebih bijak 💚")
