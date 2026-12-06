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

st.title("Kabisat & Kalender")
st.markdown("<p style='text-align:center; font-size:18px;'>Halo Naomi! ✨<br>Setiap tanggal punya cerita, yuk cari tahu hari spesialmu di sini!</p>", unsafe_allow_html=True)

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
    st.subheader(f"{calendar.month_name[bulan]} {tahun_kal}")
    cal = calendar.monthcalendar(tahun_kal, bulan)
    hari = ["Sen","Sel","Rab","Kam","Jum","Sab","Min"]
    html = "<table><tr>" + "".join([f"<th>{h}</th>" for h in hari]) + "</tr>"
    for minggu in cal:
        html += "<tr>"
        for tgl in minggu:
            if tgl == 0:
                html += "<td></td>"
            elif tgl == date.today().day and bulan == date.today().month and tahun_kal == date.today().year:
                html += f"<td style='background:#BFE6FF; font-weight:bold;'>🔵 {tgl}</td>"
            else:
                html += f"<td>{tgl}</td>"
        html += "</tr>"
    html += "</table>"
    st.markdown(html, unsafe_allow_html=True)
