import streamlit as st

st.set_page_config(page_title="Cek Tahun Kabisat", page_icon="📅")
st.title("📅 Aplikasi Pengecek Tahun Kabisat")
st.write("Masukkan tahun untuk mengecek apakah tahun kabisat atau bukan.")

tahun = st.number_input("Masukkan Tahun", min_value=1, max_value=9999, value=2024, step=1)

if st.button("Cek Tahun"):
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        st.success(f"✅ Tahun {tahun} adalah TAHUN KABISAT!")
        st.balloons()
    else:
        st.error(f"❌ Tahun {tahun} BUKAN tahun kabisat.")

st.write("---")
st.caption("Dibuat oleh Naomi Amanda")
