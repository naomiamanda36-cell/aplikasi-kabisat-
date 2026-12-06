import streamlit as st
import calendar

st.set_page_config(page_title="Kabisat & Kalender", page_icon="📅")
st.title("📅 Aplikasi Tahun Kabisat & Kalender Bulanan")
st.write("Cek tahun kabisat dan lihat kalender bulanan di sini!")
st.write("---")

st.header("1. Cek Tahun Kabisat")
tahun = st.number_input("Masukkan Tahun", min_value=1, max_value=9999, value=2024, step=1)

if st.button("Cek Tahun"):
    kabisat = (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0)
    if kabisat:
        st.success(f"Tahun {tahun} adalah TAHUN KABISAT! Ada 366 hari, Februari ada 29 hari.")
        st.balloons()
    else:
        st.info(f"Tahun {tahun} BUKAN tahun kabisat. Ada 365 hari, Februari ada 28 hari.")

st.write("---")

st.header("2. Kalender Bulanan")
col1, col2 = st.columns(2)
with col1:
    bulan = st.selectbox("Pilih Bulan", list(range(1, 13)), format_func=lambda x: calendar.month_name[x])
with col2:
    tahun_kalender = st.number_input("Tahun Kalender", min_value=1, max_value=9999, value=2024, step=1)

if st.button("Tampilkan Kalender"):
    kal = calendar.month(tahun_kalender, bulan)
    st.code(kal)
    jumlah_hari = calendar.monthrange(tahun_kalender, bulan)[1]
    nama_bulan = calendar.month_name[bulan]
    st.write(f"Bulan {nama_bulan} {tahun_kalender} ada {jumlah_hari} hari")
    cal = calendar.monthcalendar(tahun_kalender, bulan)
    st.table(cal)

st.write("---")
st.caption("Dibuat oleh Naomi Amanda")
