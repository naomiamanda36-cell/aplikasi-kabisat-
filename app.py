import streamlit as st
import calendar
from datetime import date

st.set_page_config(page_title="Kabisat & Kalender", page_icon="🌙")

st.markdown("""
<style>
    .stApp {
        background-color: #0A2A5E;
        background-image:
            radial-gradient(circle, white 1.5px, transparent 1.5px),
            radial-gradient(circle, #FFE97A 1.5px, transparent 1.5px),
            radial-gradient(circle, white 1px, transparent 1px);
        background-size: 120px 120px, 180px 180px, 90px 90px;
        background-position: 0 0, 60px 40px, 30px 80px;
    }
    h1, h2, h3 { color: white !important; text-align: center; }
    p, label, span, div { color: white !important; }
    .stButton>button {
        background-color: #BFE6FF !important;
        color: black !important;
        border-radius: 20px;
        width: 100%;
        border: none;
        font-weight: bold;
    }
    .stButton>button:hover { background-color: #8FD4FF !important; color: black !important; }
    /* biar kotak input tetep keliatan */
    input, select { color: black !important; background-color: white !important; }
</style>
""", unsafe_allow_html=True)

st.title("🌙⭐ Kabisat & Kalender ⭐🌙")
st.write("Halo Naomi! Cek tahun kabisat & lihat kalender yuk ✨")
st.write("🌟 🌙 ⭐ 🌟 🌙 ⭐ 🌟 🌙")

st.divider()

# FITUR 1
st.header("1. Cek Tahun Kabisat")
tahun = st.number_input("Masukkan Tahun", min_value=1, max_value=9999, value=2026, step=1)

if st.button("Cek Tahun"):
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        st.balloons()
        st.success(f"🎉 Tahun {tahun} adalah TAHUN KABISAT! Ada 29 Februari.")
        st.snow()
    else:
        st.snow()
        st.info(f"Tahun {tahun} BUKAN tahun kabisat. Coba tahun lain yuk!")

st.divider()

# FITUR 2
st.header("2. Kalender Bulanan")
bulan = st.selectbox("Pilih Bulan", list(range(1,13)), format_func=lambda x: calendar.month_name[x])
tahun_kal = st.number_input("Tahun Kalender", min_value=1, max_value=9999, value=2026, step=1)

if st.button("Tampilkan Kalender"):
    st.balloons()
    st.subheader(f"📆 {calendar.month_name[bulan]} {tahun_kal}")
    cal = calendar.monthcalendar(tahun_kal, bulan)
    cols = st.columns(7)
    hari = ["Sen","Sel","Rab","Kam","Jum","Sab","Min"]
    for i, h in enumerate(hari):
        cols[i].markdown(f"**{h}**")
    for minggu in cal:
        cols = st.columns(7)
        for i, tgl in enumerate(minggu):
            if tgl == 0:
                cols[i].write("")
            elif tgl == date.today().day and bulan == date.today().month and tahun_kal == date.today().year:
                cols[i].markdown(f"**🌙 {tgl}**")
            else:
                cols[i].write(str(tgl))
