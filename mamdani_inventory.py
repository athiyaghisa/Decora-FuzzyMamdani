import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Konfigurasi halaman Streamlit
st.set_page_config(page_title="DECORA - SPK Fuzzy Mamdani", layout="wide")

# =====================================================================
# 1. FUNGSI KEANGGOTAAN (MEMBERSHIP FUNCTIONS)
# =====================================================================

def mu_permintaan_turun(x):
    if x <= 50: return 1.0
    elif 50 < x < 150: return (150 - x) / (150 - 50)
    else: return 0.0

def mu_permintaan_naik(x):
    if x <= 100: return 0.0
    elif 100 < x < 200: return (x - 100) / (200 - 100)
    else: return 1.0

def mu_stok_sedikit(x):
    if x <= 100: return 1.0
    elif 100 < x < 172: return (172 - x) / (172 - 100)
    else: return 0.0

def mu_stok_sedang(x):
    if x <= 150 or x >= 248: return 0.0
    elif 150 < x <= 172: return (x - 150) / (172 - 150)
    elif 172 < x < 200: return 1.0
    elif 200 <= x < 248: return (248 - x) / (248 - 200)

def mu_stok_banyak(x):
    if x <= 240: return 0.0
    elif 240 < x < 248: return (x - 240) / (248 - 240)
    else: return 1.0

def mu_lama_cepat(x):
    if x <= 7: return 1.0
    elif 7 < x < 14: return (14 - x) / (14 - 7)
    else: return 0.0

def mu_lama_normal(x):
    if x <= 12 or x >= 60: return 0.0
    elif 12 < x <= 14: return (x - 12) / (14 - 12)
    elif 14 < x < 40: return 1.0
    elif 40 <= x < 60: return (60 - x) / (60 - 40)

def mu_lama_lambat(x):
    if x <= 50: return 0.0
    elif 50 < x < 60: return (x - 50) / (60 - 50)
    else: return 1.0

def mu_pemesanan_sedikit(x):
    if x <= 200: return 1.0
    elif 200 < x < 300: return (300 - x) / (300 - 200)
    else: return 0.0

def mu_pemesanan_banyak(x):
    if x <= 250: return 0.0
    elif 250 < x < 461: return (x - 250) / (461 - 250)
    else: return 1.0

# =====================================================================
# 2. INTERFACE UTAMA & SIDEBAR (REKA BENTUK RAPAT & SUB-JUDUL BARU)
# =====================================================================

with st.sidebar:
    # HTML dirapatkan margin dan padding untuk menghilangkan jarak yang terlalu jauh
    logo_html = """
<div style="text-align: center; margin-top: -30px; margin-bottom: 0px; padding: 0px;">
<svg width="75" height="75" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
<rect x="5" y="5" width="90" height="90" rx="20" fill="#1E3A8A" fill-opacity="0.2" stroke="#2E76B6" stroke-width="2"/>
<rect x="25" y="25" width="50" height="50" rx="6" stroke="#FFFFFF" stroke-width="4" />
<line x1="50" y1="25" x2="50" y2="75" stroke="#FFFFFF" stroke-width="2" stroke-dasharray="2 2"/>
<line x1="25" y1="50" x2="75" y2="50" stroke="#FFFFFF" stroke-width="2"/>
<path d="M15 75 L35 45 L65 45 L85 20" stroke="#2E76B6" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="50" cy="45" r="4" fill="#FFFFFF"/>
</svg>
<h1 style="color: #FFFFFF; font-family: 'Inter', sans-serif; font-size: 2.0rem; font-weight: 800; letter-spacing: 4px; margin: 5px 0 0 0;">DECORA</h1>
<p style="color: #2E76B6; font-size: 0.7rem; font-weight: 600; letter-spacing: 1px; margin: 2px 0 0 0; text-transform: uppercase;">Aluminium Decision System</p>
</div>
"""
    st.markdown(logo_html, unsafe_allow_html=True)
    st.markdown("<div style='margin-top: -10px;'></div>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.header("Input Parameter")
    input_permintaan = st.number_input("Masukkan Jumlah Permintaan:", min_value=0.0, value=213.0, step=1.0)
    input_stok       = st.number_input("Masukkan Jumlah Stok Sisa:", min_value=0.0, value=127.0, step=1.0)
    input_lama_pesan = st.number_input("Masukkan Waktu Pengiriman (Hari):", min_value=0.0, value=60.0, step=1.0)
    st.markdown("---")

# Halaman Utama (Main Panel)
st.header("Metode Fuzzy Inference System (FIS) Mamdani")
st.markdown("---")

# =====================================================================
# 3. PROSES KOMPUTASI FUZZY
# =====================================================================

# Fuzzifikasi Input
p_turun = mu_permintaan_turun(input_permintaan)
p_naik = mu_permintaan_naik(input_permintaan)

s_sedikit = mu_stok_sedikit(input_stok)
s_sedang = mu_stok_sedang(input_stok)
s_banyak = mu_stok_banyak(input_stok)

l_cepat = mu_lama_cepat(input_lama_pesan)
l_normal = mu_lama_normal(input_lama_pesan)
l_lambat = mu_lama_lambat(input_lama_pesan)

# Evaluasi Rule (MIN)
r1 = min(p_turun, s_sedikit)
r2 = min(p_turun, s_sedang)
r3 = min(p_turun, s_banyak)
r4 = min(p_naik, s_sedikit, l_lambat)
r5 = min(p_naik, s_sedang, l_lambat)
r6 = min(p_naik, s_banyak, l_lambat)
r7 = min(p_naik, s_sedikit, l_normal)
r8 = min(p_naik, s_sedikit, l_cepat)
r9 = min(p_naik, s_sedang, l_normal)
r10 = min(p_naik, s_sedang, l_cepat)
r11 = min(p_naik, s_banyak, l_normal)
r12 = min(p_naik, s_banyak, l_cepat)

# Agregasi Komposisi Aturan (MAX)
m_sedikit = max(r1, r2, r3, r6, r11, r12)
m_banyak = max(r4, r5, r7, r8, r9, r10)

# Defuzzifikasi Centroid
x_output = np.linspace(200, 461, 1000)
numerator = 0
denominator = 0
y_gabungan = []

for x in x_output:
    area_sedikit = min(m_sedikit, mu_pemesanan_sedikit(x))
    area_banyak = min(m_banyak, mu_pemesanan_banyak(x))
    area_gabungan = max(area_sedikit, area_banyak)
    
    y_gabungan.append(area_gabungan)
    numerator += x * area_gabungan
    denominator += area_gabungan

hasil_defuzzifikasi = numerator / denominator if denominator != 0 else 0

# =====================================================================
# 4. TAMPILAN HASIL AKHIR & KESIMPULAN
# =====================================================================

st.header("Hasil Analisis Keputusan")
col_A, col_B = st.columns(2)

with col_A:
    st.metric(label="Rekomendasi Jumlah Harus Dipesan", value=f"{hasil_defuzzifikasi:.2f} Batang")
with col_B:
    st.info(f"**Kesimpulan Bisnis:** Berdasarkan analisis logika fuzzy, disarankan untuk melakukan order ulang barang sebanyak **{hasil_defuzzifikasi:.2f}** batang guna menjaga stabilitas inventory gudang.")

# Tampilkan nilai derajat keanggotaan dalam bentuk ekspander rapi
with st.expander("Lihat Detail Nilai Derajat Keanggotaan (Fuzzifikasi)"):
    col1, col2, col3 = st.columns(3)
    col1.write(f"**Permintaan:**\n- Turun: {p_turun:.2f}\n- Naik: {p_naik:.2f}")
    col2.write(f"**Stok Sisa:**\n- Sedikit: {s_sedikit:.2f}\n- Sedang: {s_sedang:.2f}\n- Banyak: {s_banyak:.2f}")
    col3.write(f"**Lama Pengiriman:**\n- Cepat: {l_cepat:.2f}\n- Normal: {l_normal:.2f}\n- Lambat: {l_lambat:.2f}")
    st.write(f"**Hasil Komposisi Aturan:** Pemesanan Sedikit = {m_sedikit:.3f} | Pemesanan Banyak = {m_banyak:.3f}")

st.markdown("---")
st.header("Visualisasi Kurva & Grafik Keputusan")

# =====================================================================
# 5. GENERATOR 4 DIAGRAM PER VARIABEL
# =====================================================================

# Baris 1: Grafik Variabel Input 1 & Input 2
row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    fig1, ax1 = plt.subplots(figsize=(6, 3))
    x_p = np.linspace(0, 250, 500)
    ax1.plot(x_p, [mu_permintaan_turun(x) for x in x_p], 'r', label='Turun')
    ax1.plot(x_p, [mu_permintaan_naik(x) for x in x_p], 'b', label='Naik')
    ax1.axvline(x=input_permintaan, color='black', linestyle=':', label=f'Input: {input_permintaan}')
    ax1.set_title("Variabel 1: Permintaan")
    ax1.set_ylabel(r"$\mu$")
    ax1.grid(True, alpha=0.4)
    ax1.legend()
    st.pyplot(fig1)

with row1_col2:
    fig2, ax2 = plt.subplots(figsize=(6, 3))
    x_s = np.linspace(50, 300, 500)
    ax2.plot(x_s, [mu_stok_sedikit(x) for x in x_s], 'g', label='Sedikit')
    ax2.plot(x_s, [mu_stok_sedang(x) for x in x_s], 'orange', label='Sedang')
    ax2.plot(x_s, [mu_stok_banyak(x) for x in x_s], 'purple', label='Banyak')
    ax2.axvline(x=input_stok, color='black', linestyle=':', label=f'Input: {input_stok}')
    ax2.set_title("Variabel 2: Stok Sisa")
    ax2.set_ylabel(r"$\mu$")
    ax2.grid(True, alpha=0.4)
    ax2.legend()
    st.pyplot(fig2)

# Baris 2: Grafik Variabel Input 3 & Output Hasil Akhir
row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    fig3, ax3 = plt.subplots(figsize=(6, 3))
    x_l = np.linspace(0, 70, 500)
    ax3.plot(x_l, [mu_lama_cepat(x) for x in x_l], 'c', label='Cepat')
    ax3.plot(x_l, [mu_lama_normal(x) for x in x_l], 'm', label='Normal')
    ax3.plot(x_l, [mu_lama_lambat(x) for x in x_l], 'y', label='Lambat')
    ax3.axvline(x=input_lama_pesan, color='black', linestyle=':', label=f'Input: {input_lama_pesan}')
    ax3.set_title("Variaset 3: Lama Pengiriman")
    ax3.set_ylabel(r"$\mu$")
    ax3.grid(True, alpha=0.4)
    ax3.legend()
    st.pyplot(fig3)

with row2_col2:
    fig4, ax4 = plt.subplots(figsize=(6, 3))
    y_sedikit_dasar = [mu_pemesanan_sedikit(x) for x in x_output]
    y_banyak_dasar = [mu_pemesanan_banyak(x) for x in x_output]
    
    ax4.plot(x_output, y_sedikit_dasar, 'r--', alpha=0.5, label='Sedikit')
    ax4.plot(x_output, y_banyak_dasar, 'b--', alpha=0.5, label='Banyak')
    ax4.fill_between(x_output, 0, y_gabungan, color='orange', alpha=0.4, label='Area Mamdani')
    ax4.axvline(x=hasil_defuzzifikasi, color='green', linewidth=2, label=f'Centroid: {hasil_defuzzifikasi:.2f}')
    
    ax4.set_title("Variabel 4: Hasil Keputusan Pemesanan")
    ax4.set_ylabel(r"$\mu$")
    ax4.set_xlim(200, 461)
    ax4.grid(True, alpha=0.4)
    ax4.legend()
    st.pyplot(fig4)