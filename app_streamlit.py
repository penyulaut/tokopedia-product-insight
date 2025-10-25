import streamlit as st
import pandas as pd
import altair as alt
from scrapping import scrape_tokopedia, load_tokopedia_data

# Konfigurasi halaman
st.set_page_config(page_title="Tokopedia Scraper", layout="wide")

st.title("🛒 Tokopedia Scraper & Analyzer")

base_url = "https://www.tokopedia.com/search?st=&q="

# Input kata kunci dari user
input_link = st.text_input("Mau cari apa di Tokopedia?")

url = base_url + input_link

if st.button("Mulai Scraping"):
    with st.spinner("Sedang melakukan scraping..."):
        file_excel = scrape_tokopedia(url)
        st.success(f"✅ Scraping selesai! Data disimpan di **{file_excel}**")

# Load data hasil scraping
df = load_tokopedia_data()

if not df.empty:
    st.subheader("📦 Data Produk Tokopedia")
    st.dataframe(df, use_container_width=True)

    # Konversi harga & terjual ke angka
    df['Harga Produk (angka)'] = df['Harga Produk'].str.replace(r'[^0-9]', '', regex=True).astype(float)
    df['Jumlah Terjual'] = df['Terjual'].str.replace(r'[^0-9]', '', regex=True).astype(float)

    st.subheader("📊 Analisis Data")

    # Rata-rata harga
    avg_price = df['Harga Produk (angka)'].mean()
    st.metric("💰 Rata-rata Harga Produk", f"Rp {avg_price:,.0f}")

    # Produk dengan penjualan terbanyak
    best_seller = df.loc[df['Jumlah Terjual'].idxmax()]
    st.subheader("🔥 Produk Terlaris")
    st.markdown(f"**{best_seller['Nama Produk']}** — Terjual: {best_seller['Terjual']}")


    # =============================
    # Produk termurah & termahal
    # =============================
    st.subheader("💵 Produk Termurah dan Termahal")

    cheapest = df.loc[df['Harga Produk (angka)'].idxmin()]
    most_expensive = df.loc[df['Harga Produk (angka)'].idxmax()]

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Harga Termurah")
        st.image(cheapest['Gambar Produk'], width=250)
        st.markdown(f"**Nama:** {cheapest['Nama Produk']}")
        st.markdown(f"**Harga:** {cheapest['Harga Produk']}")
        st.markdown(f"[🔗 Lihat Produk]({cheapest['Link Produk']})")

    with col2:
        st.markdown("### Harga Termahal")
        st.image(most_expensive['Gambar Produk'], width=250)
        st.markdown(f"**Nama:** {most_expensive['Nama Produk']}")
        st.markdown(f"**Harga:** {most_expensive['Harga Produk']}")
        st.markdown(f"[🔗 Lihat Produk]({most_expensive['Link Produk']})")


    # =============================
    # Grafik harga vs jumlah terjual (tanpa nama produk)
    # =============================
    st.subheader("📈 Grafik Harga vs Jumlah Terjual")

    df_chart = df[['Harga Produk (angka)', 'Jumlah Terjual']].reset_index(drop=True)
    st.bar_chart(df_chart, use_container_width=True)


    # =============================
    # Top 5 Produk Terlaris (dengan gambar)
    # =============================
    st.subheader("🔥 Top 5 Produk Terlaris")

    top_sold = df.sort_values(by='Jumlah Terjual', ascending=False).head(5).reset_index(drop=True)

    for idx, row in top_sold.iterrows():
        col1, col2 = st.columns([1, 3])
        
        with col1:
            if row['Gambar Produk']:
                try:
                    st.image(row['Gambar Produk'], width=120)
                except:
                    st.text("🖼️ Gambar tidak tersedia")
            else:
                st.text("🖼️ Tidak ada gambar")
        
        with col2:
            st.markdown(f"### {idx+1}. {row['Nama Produk']}")
            st.markdown(f"💰 **Harga:** {row['Harga Produk']}")
            st.markdown(f"📦 **Terjual:** {row['Terjual']}")
            st.markdown(f"[🔗 Lihat Produk di Tokopedia]({row['Link Produk']})")
        
        st.markdown("---")



else:
    st.warning("Belum ada data. Masukkan kata kunci pencarian dan klik **'Mulai Scraping'**.")
