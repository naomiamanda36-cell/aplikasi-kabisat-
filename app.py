import streamlit as st
import calendar
from datetime import date

st.set_page_config(page_title="Kabisat & Kalender", page_icon="📅")

st.markdown("""
<style>
    .stApp {
        background-color: #0A2A5E;
        background-image:
            radial-gradient(circle, white 1.5px, transparent 1.5px),
            radial-gradient(circle, #FFE97A 1.5px, transparent 1.5px);
        background-size: 120px 120px, 180px 180px;
        background-position: 0 0, 60px 40px;
    }
    h1, h2, h3 { color: white !important; text-align: center; }
    p, label, span { color: white !important; }
    .stButton>button {
        background-color: #BFE6FF !important;
        color: black !important;
        border-radius: 20px;
        width: 100%;
        border: none;
        font-weight: bold;
    }
    .stButton>button:hover { background-color: #8FD4FF !important; color: black !important; }
    input, select { color: black !important; background-color: white !important; }
    table { width: 100%; border-collapse: collapse; background: white; border-radius: 12px; overflow: hidden; }
    th { background: #BFE6FF; color: black !important; padding: 8px; text-align: center; }
    td { color: black !important; padding: 10px; text-align: center; border: 1px solid #E0E0E0; }
</style>
""", unsafe_allow_html=True)

def zodiak(d, m):
    if m == 3 and d >= 21: return "Aries"
    if m == 4 and d <= 19: return "Aries"
    if m == 4 and d >= 20: return "Taurus"
    if m == 5 and d <= 20: return "Taurus"
    if m == 5 and d >= 21: return "Gemini"
    if m == 6 and d <= 20: return "Gemini"
    if m == 6 and d >= 21: return "Cancer"
    if m == 7 and d <= 22: return "Cancer"
    if m == 7 and d >= 23: return "Leo"
    if m == 8 and d <= 22: return "Leo"
    if m == 8 and d >= 23: return "Virgo"
    if m == 9 and d <= 22: return "Virgo"
    if m == 9 and d >= 23: return "Libra"
    if m == 10 and d <= 22: return "Libra"
    if m == 10 and d >= 23: return "Scorpio"
    if m == 11 and d <= 21: return "Scorpio"
    if m == 11 and d >= 22: return "Sagitarius"
    if m == 12 and d <= 21: return "Sagitarius"
    if m == 12 and d >= 22: return "Capricorn"
    if m == 1 and d <= 19: return "Capricorn"
    if m == 1 and d >= 20: return "Aquarius"
    if m == 2 and d <= 18: return "Aquarius"
    return "Pisces"

st.title("Kabisat & Kalender")
st.markdown("<p style='text-align:center; font-size:18px;'>Halo Naomi! ✨<br>Setiap tanggal punya cerita, yuk cari tahu hari spesialmu di sini!</p>", unsafe_allow_html=True)

st.divider()

# 1. KABISAT
st.header("1. Cek Tahun Kabisat")
tahun = st.number_input("Masukkan Tahun", min_value=1, max_value=9999, value=2026, step=1)
if st.button("Cek Tahun"):
   
