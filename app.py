import streamlit as st

st.set_page_config(
    page_title="SehatCloud",
    page_icon="🏥"
)

st.title("🏥 SehatCloud")
st.subheader("Sistem Konsultasi Kesehatan")

menu = st.sidebar.selectbox(
    "Menu",
    ["Beranda", "Konsultasi", "Tentang"]
)

if menu == "Beranda":
    st.header("Selamat Datang")
    st.write(
        "SehatCloud merupakan sistem konsultasi "
        "kesehatan berbasis Cloud Computing."
    )

elif menu == "Konsultasi":
    st.header("Form Konsultasi")

    nama = st.text_input("Nama")
    keluhan = st.text_area("Keluhan")

    if st.button("Kirim"):
        if nama and keluhan:
            st.success("Konsultasi berhasil dikirim.")
        else:
            st.warning("Lengkapi data terlebih dahulu.")

elif menu == "Tentang":
    st.header("Tentang SehatCloud")
    st.write(
        "Website ini dibuat menggunakan Python dan Streamlit."
    )