import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.set_page_config(
    page_title="PREDIKSI RISIKO PENYAKIT STROKE",
    page_icon="📈",
)

# ----- CSS footer -----
st.markdown("""
    <style>
        .sidebar-footer {
            position: fixed;
            bottom: 20px;
            left: 0;
            width: 250px;
            padding-left: 20px;
            font-size: 13px;      
            color: #912b48;
        }
    </style>
""", unsafe_allow_html=True)

# ----- Footer Sidebar -----
st.sidebar.markdown("""
<div class="sidebar-footer">
    <b>Dibuat oleh:</b><br>
    - Suci Nurhaliza<br>
    - Leilani Nawwira<br>
    - Zakiya Aulia<br>
    - Nabila Dwi Benanda<br><br>
    <span style='font-size:11px;'>Copyright © 2025 Kelompok 13</span>
</div>
""", unsafe_allow_html=True)

st.title("Input Data")


# Inisialisasi session state
if "data" not in st.session_state:
    st.session_state.data = None


if "show" not in st.session_state:
    st.session_state.show = False


if "uploaded_file_name" not in st.session_state:
    st.session_state.uploaded_file_name = None


if "file_type" not in st.session_state:
    st.session_state.file_type = None


st.header("Silahkan Inputkan Data")


# Menampilkan file yang sudah diupload sebelumnya
if st.session_state.uploaded_file_name:
    st.write(f"File yang sedang digunakan: {st.session_state.uploaded_file_name}")


uploaded_file = st.file_uploader("Unggah file Excel atau CSV", type=["xlsx", "csv"])


if uploaded_file is not None:
    try:
        # Simpan nama file dan tipe ke session state
        st.session_state.uploaded_file_name = uploaded_file.name
        st.session_state.file_type = uploaded_file.type
       
        if uploaded_file.name.endswith(".csv"):
            st.session_state.data = pd.read_csv(uploaded_file)
        elif uploaded_file.name.endswith(".xlsx"):
            st.session_state.data = pd.read_excel(uploaded_file)
       
        if st.session_state.show:
            if st.button("Tutup "):
                st.session_state.show = False
        else:
            if st.button("buka.."):
                st.session_state.show = True


        if st.session_state.show:  
            st.write("Data yang diunggah:")
            st.dataframe(st.session_state.data)
           
            # Tampilkan informasi tambahan tentang data
            st.write("Informasi Data:")
            st.write(f"Jumlah Baris: {st.session_state.data.shape[0]}")
            st.write(f"Jumlah Kolom: {st.session_state.data.shape[1]}")


    except Exception as e:
        st.error(f"Terjadi kesalahan saat membaca file: {e}")


# Menampilkan data yang sudah ada di session state
elif st.session_state.data is not None:
    if st.session_state.show:
        if st.button("Tutup "):
            st.session_state.show = False
    else:
        if st.button("buka"):
            st.session_state.show = True


    if st.session_state.show:  
        st.write("Data yang diunggah:")
        st.dataframe(st.session_state.data)
       
        # Tampilkan informasi tambahan tentang data
        st.write("Informasi Data:")
        st.write(f"Jumlah Baris: {st.session_state.data.shape[0]}")
        st.write(f"Jumlah Kolom: {st.session_state.data.shape[1]}")


# # Tombol untuk menghapus data
# if st.session_state.data is not None:
#     if st.button("Hapus"):
#         st.session_state.data = None
#         st.session_state.uploaded_file_name = None
#         st.session_state.file_type = None
#         st.session_state.show = False
#         st.success("Data berhasil dihapus")
