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
.stButton>button { background-color: #BFE6FF !important; color: black !important; border-radius: 20px; width: 100%; border: none; font-weight: bold; }
input, select { color: black !important; background-color: white !important; }
table { width: 100%; background: white; border-radius: 12px; }
th { background: #BFE6FF; color: black !important; padding: 8px; text-align: center; }
td { color: black !important; padding: 10px; text-align: center; border: 1px solid #E0E0E0; }
</style>
""", unsafe_allow_html=True)

def get_zodiak(d, m):
    zodiaks = [
        (1, 20, "Aquarius"),
        (2, 19, "Pisces"),
        (3, 21, "Aries"),
        (4, 20, "Taurus"),
        (5, 21, "Gemini"),
        (6, 21, "Cancer"),
        (7, 23, "Leo"),
        (8, 23, "Virgo"),
        (9, 23, "Libra"),
        (10, 23, "Scorpio"),
        (11, 22, "Sagitarius"),
        (12, 22, "Capricorn"),
    ]
    hasil = "Capricorn"
    for bulan_z, tanggal_z, nama in zodiaks:
        if (m == bulan_z and d >= tanggal_z) or (m == bulan_z + 1 and d < tanggal_z):
            hasil = nama
    return hasil

st.title("Kabisat & Kalender")
st.markdown("<p style='text-align:center;'>Hallo sobat! setiap tanggal punya cerita, yuk cari tahu hari spesial mu disini! ✨</p>", unsafe_allow_html=True)
st.divider()

st.header("1. Cek Tahun Kabisat")
tahun = st.number_input("Masukkan Tahun", min_value=1, max_value=9999, value=2026, step=1)
if st.button("Cek Tahun"):
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        st.balloons()
        st.success(f"Tahun {tahun} adalah TAHUN KABISAT! Ada 29 Februari.")
        st.snow()
    else:
        st.snow()
        st.info(f"Tahun {tahun} BUKAN tahun kabisat.")

st.divider()

st.header("2. Kalender Bulanan")
bulan = st.selectbox("Pilih Bulan", list(range(1, 13)), format_func=lambda x: calendar.month_name[x])
tahun_kal = st.number_input("Tahun Kalender", min_value=1, max_value=9999, value=2026, step=1)
if st.button("Tampilkan Kalender"):
    st.balloons()
    st.subheader(f"{calendar.month_name[bulan]} {tahun_kal}")
    cal = calendar.monthcalendar(tahun_kal, bulan)
    hari = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]
    html = "<table><tr>"
    for h in hari:
        html += f"<th>{h}</th>"
    html += "</tr>"
    for minggu in cal:
        html += "<tr>"
        for tgl in minggu:
            if tgl == 0:
                html += "<td></td>"
            else:
                html += f"<td>{tgl}</td>"
        html += "</tr>"
    html += "</table>"
    st.markdown(html, unsafe_allow_html=True)

st.divider()

st.header("3. Cek Hari Lahir & Zodiak")
tgl_lahir = st.date_input("Pilih Tanggal Lahirmu", value=date(2010, 1, 1))
if st.button("Cek Hari Lahirku"):
    st.balloons()
    st.snow()
    nama_hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
    hari_lahir = nama_hari[tgl_lahir.weekday()]
    z = get_zodiak(tgl_lahir.day, tgl_lahir.month)
    st.success(f"Kamu lahir hari {hari_lahir}!")
    st.info(f"Zodiak kamu adalah {z}!")

st.divider()

st.header("4. Countdown ke Ultah")
tgl_ultah = st.date_input("Pilih Tanggal Ultahmu", value=date(2026, 1, 1), key="ultah")
if st.button("Hitung Mundur Ultahku"):
    hari_ini = date.today()
    ultah_tahun_ini = date(hari_ini.year, tgl_ultah.month, tgl_ultah.day)
    if ultah_tahun_ini < hari_ini:
        ultah_berikutnya = date(hari_ini.year + 1, tgl_ultah.month, tgl_ultah.day)
    else:
        ultah_berikutnya = ultah_tahun_ini
    if ultah_berikutnya == hari_ini:
        st.balloons()
        st.snow()
        st.success("SELAMAT ULANG TAHUN!! Hari ini ultah kamu!")
    else:
        sisa = (ultah_berikutnya - hari_ini).days
        st.balloons()
        st.success(f"Tinggal {sisa} hari lagi menuju ultah kamu!")
        st.divider()
st.markdown("<p style='text-align:center; font-size:14px;'>Dibuat dengan 💙 oleh Naomi ✨</p>", unsafe_allow_html=True)
