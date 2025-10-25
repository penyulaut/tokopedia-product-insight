# scraper_tokopedia.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from bs4 import BeautifulSoup
import pandas as pd
import time
import os

def scrape_tokopedia(url, output_file='tokopedia_data.xlsx'):
    opsi = webdriver.ChromeOptions()
    # opsi.add_argument('--headless')
    opsi.add_argument('--no-sandbox')
    opsi.add_argument('--disable-dev-shm-usage')

    servis = Service('chromedriver.exe')
    driver = webdriver.Chrome(service=servis, options=opsi)

    print(f"Membuka URL: {url}")
    driver.set_window_size(1300, 800)
    driver.get(url)

    # Scroll agar semua produk muncul
    rentang = 500
    for i in range(1, 11):
        driver.execute_script(f"window.scrollTo(0, {i * rentang});")
        print(f"Scrolled ke: {i * rentang}")
        time.sleep(1)

    time.sleep(3)
    content = driver.page_source
    driver.quit()

    data = BeautifulSoup(content, 'html.parser')

    list_nama, list_gambar, list_harga, list_link, list_terjual = [], [], [], [], []

    for area in data.find_all('div', class_='css-5wh65g'):
        nama = area.find('div', class_='SzILjt4fxHUFNVT48ZPhHA==')
        nama = nama.get_text() if nama else None

        gambar = area.find('img')
        gambar = gambar['src'] if gambar else None

        harga = area.find('div', class_='urMOIDHH7I0Iy1Dv2oFaNw==')
        harga = harga.get_text() if harga else None

        link = area.find('a')
        link = link['href'] if link else None

        terjual = area.find('span', class_='u6SfjDD2WiBlNW7zHmzRhQ==')
        terjual = terjual.get_text() if terjual else "0 terjual"

        list_nama.append(nama)
        list_gambar.append(gambar)
        list_harga.append(harga)
        list_link.append(link)
        list_terjual.append(terjual)

    df = pd.DataFrame({
        'Nama Produk': list_nama,
        'Gambar Produk': list_gambar,
        'Harga Produk': list_harga,
        'Link Produk': list_link,
        'Terjual': list_terjual
    })

    df.to_excel(output_file, index=False)
    print(f"Data disimpan ke {output_file}")
    return output_file


def load_tokopedia_data(output_file='tokopedia_data.xlsx'):
    """Load file Excel hasil scraping jika sudah ada."""
    if os.path.exists(output_file):
        df = pd.read_excel(output_file)
        return df
    else:
        return pd.DataFrame()
