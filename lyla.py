import streamlit as st

st.set_page_config(
    page_title="Matematika Geometri",
    page_icon="🏆"
)

with st.sidebar:
    col1, col2, col3 = st.columns([1,2,1])

    col2.image("lyla.jpeg")

    st.title("Bangun Datar")

    pilihan = st.selectbox(
        "Pilihan Bangun Datar",
        ["Persegi", "Persegi Panjang", "Lingkaran", "Jajar Genjang", "Belah Ketupat"]
    )

    st.caption("Dibuat dengan :fire: oleh **Lyla Dian Yulianingsih**")

match pilihan:

    case "Persegi":
        st.title("Persegi")
        st.markdown("Menghitung `luas` dan `keliling` persegi")

        sisi = st.number_input("Masukkan Sisi", min_value=0.0)

        if st.button("Hitung", type="primary"):
            luas = sisi * sisi
            keliling = 4 * sisi

            col1, col2 = st.columns([2,2])
            with col1:
                st.metric("Luas", value=luas, border=True)
            with col2:
                st.metric("keliling", value=keliling, border=True)
            st.balloons()

    case "Persegi Panjang":
        st.title("Persegi Panjang")
        st.markdown("Menghitung `luas` dan `keliling` persegi panjang")

        panjang = st.number_input("Masukkan Panjang", min_value=0.0)
        lebar = st.number_input("Masukkan Lebar", min_value=0.0)

        if st.button("Hitung", type="primary"):
            luas = panjang * lebar
            keliling = 2 * (panjang + lebar)

            col1, col2 = st.columns([2,2])
            with col1:
                st.metric("Luas", value=luas, border=True)
            with col2:
                st.metric("keliling", value=keliling, border=True)
            st.balloons()

    case "Lingkaran":
        st.title("Lingkaran")
        st.markdown("Menghitung `luas` dan `keliling` lingkaran")

        jari_jari = st.number_input("Masukkan Jari-jari", min_value=0.0)

        if st.button("Hitung", type="primary"):
            luas = 3.14 * jari_jari ** 2
            keliling = 2 * 3.14 * jari_jari

            col1, col2 = st.columns([2,2])
            with col1:
                st.metric("Luas", value=luas, border=True)
            with col2:
                st.metric("keliling", value=keliling, border=True)
            st.balloons()

    case "Jajar Genjang":
        st.title("Jajar Genjang")
        st.markdown("Menghitung `luas` dan `keliling` jajar genjang")

        alas = st.number_input("Masukkan Alas", min_value=0.0)
        tinggi = st.number_input("Masukkan Tinggi", min_value=0.0)

        sisi_miring = st.number_input("Masukkan Sisi Miring", min_value=0.0)

        if st.button("Hitung", type="primary"):
            luas = alas * tinggi
            keliling = 2 * (alas + sisi_miring)

            col1, col2 = st.columns([2,2])

            with col1:
                st.metric("Luas", value=f"{luas:.2f}", border=True)

            with col2:
                st.metric("Keliling", value=f"{keliling:.2f}", border=True)

            st.snow()

    case "Belah Ketupat":
        st.title("Belah Ketupat")
        st.markdown("Menghitung `luas` dan `keliling` belah ketupat")

        diagonal1 = st.number_input("Masukkan Diagonal 1", min_value=0.0)
        diagonal2 = st.number_input("Masukkan Diagonal 2", min_value=0.0)

        sisi = st.number_input("Masukkan Panjang Sisi", min_value=0.0)

        if st.button("Hitung", type="primary"):
            luas = 0.5 * diagonal1 * diagonal2
            keliling = 4 * sisi

            col1, col2 = st.columns([2,2])

            with col1:
                st.metric("Luas", value=f"{luas:.2f}", border=True)

            with col2:
                st.metric("Keliling", value=f"{keliling:.2f}", border=True)

            st.snow()

    case _:
        st.error("Terjadi kesalahan")