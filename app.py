import streamlit as st

st.set_page_config(
    page_title="SuciSehatCloud",
    page_icon="🩺",
    layout="wide"
)

# Desain tampilan
st.markdown("""
<style>
.stApp {
    background-color: #f4f8fc;
}

.hero {
    background: linear-gradient(120deg, #075985, #0d9488);
    padding: 40px;
    border-radius: 20px;
    color: white;
}

.hero h1 {
    color: white;
    font-size: 38px;
}

.hero p {
    color: white;
    font-size: 17px;
}

[data-testid="stSidebar"] {
    background-color: #e8f2fa;
}

.stButton > button {
    background-color: #087eaa;
    color: white;
    border-radius: 10px;
    width: 100%;
}

h2, h3 {
    color: #075985;
}
</style>
""", unsafe_allow_html=True)

# Penyimpanan sementara
if "riwayat" not in st.session_state:
    st.session_state.riwayat = []

# Sidebar
with st.sidebar:
    st.title("🩺 SuciSehatCloud")
    st.caption("Healthcare System")
    menu = st.radio(
        "Navigasi",
        ["Beranda", "Konsultasi", "Riwayat", "Tentang"]
    )

# Halaman Beranda
if menu == "Beranda":

    st.markdown("""
    <div class="hero">
        <h1>Selamat Datang di SuciSehatCloud</h1>
        <p>
        Layanan konsultasi kesehatan berbasis Cloud Computing
        yang mudah diakses melalui laptop dan smartphone.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.subheader("Layanan Kami")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("👩🏻‍⚕️ Konsultasi Kesehatan")
        st.write("Kirim keluhan melalui formulir konsultasi.")

    with col2:
        st.info("📋 Riwayat Konsultasi")
        st.write("Lihat konsultasi yang telah dikirim.")

    with col3:
        st.info("☁️ Akses Online")
        st.write("Website dapat diakses melalui internet.")

    st.subheader("Mengapa SehatCloud?")

    st.write("✔ Mudah digunakan")
    st.write("✔ Tampilan sederhana dan modern")
    st.write("✔ Dapat diakses melalui HP dan laptop")

# Halaman Konsultasi
elif menu == "Konsultasi":

    st.title("👩🏻‍⚕️ Konsultasi Kesehatan")

    st.warning(
        "Gunakan data simulasi. Jangan masukkan "
        "informasi kesehatan pribadi."
    )

    with st.form("form_konsultasi"):
        nama = st.text_input("Nama")
        keluhan = st.text_area("Keluhan")
        kirim = st.form_submit_button("Kirim Konsultasi")

    if kirim:
        if nama and keluhan:
            st.session_state.riwayat.append({
                "Nama": nama,
                "Keluhan": keluhan,
                "Status": "Menunggu"
            })
            st.success("Konsultasi berhasil dikirim.")
        else:
            st.warning("Lengkapi data terlebih dahulu.")

# Halaman Riwayat
elif menu == "Riwayat":

    st.title("📋 Riwayat Konsultasi")

    if st.session_state.riwayat:
        st.dataframe(
            st.session_state.riwayat,
            use_container_width=True
        )
    else:
        st.info("Belum ada konsultasi.")

# Halaman Tentang
elif menu == "Tentang":

    st.title("☁️ Tentang SuciSehatCloud")

    st.write(
        "SehatCloud merupakan sistem konsultasi kesehatan "
        "berbasis Cloud Computing yang dikembangkan "
        "menggunakan Python dan Streamlit."
    )

    st.subheader("Teknologi")
    st.write("• Python")
    st.write("• Streamlit")
    st.write("• Streamlit Community Cloud")

    st.caption("Aplikasi demonstrasi pembelajaran.")