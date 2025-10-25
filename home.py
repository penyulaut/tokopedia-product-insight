import streamlit as st
import pandas as pd

st.title("Selamat Datang di Aplikasi Scraping Tokopedia")
st.write("Aplikasi ini digunakan untuk melakukan scraping data produk dari Tokopedia.")

df = pd.read_excel("tokped_stik_ps4.xlsx")
st.header("Data Produk Tokopedia")
df