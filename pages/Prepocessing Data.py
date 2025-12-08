import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.preprocessing import LabelEncoder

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

st.title("Preprocessing Data")

if "data_preprocessed" not in st.session_state:
    st.session_state.data_preprocessed = False

if "data_encoded" not in st.session_state:
    st.session_state.data_encoded = False

if "data" not in st.session_state:
    st.session_state.data = None

if "numerical_features" not in st.session_state:
    st.session_state.numerical_features = None

if "categorical_features" not in st.session_state:
    st.session_state.categorical_features = None

st.header("Mulai Preprocessing Data")
if st.session_state.data is not None:
    st.write("Data Asli:")
    st.dataframe(st.session_state.data)
    
    # Tab untuk memisahkan preprocessing dan analisis
    tab1, tab2, tab3 = st.tabs(["Analisis Data", "Preprocessing", "Split Data"])
    
    with tab1:
        # Missing Values
        
        # Statistik Deskriptif
        st.write("Statistik Deskriptif:")
        st.write(st.session_state.data.describe())
        
        # Cek Missing Values
        st.write("Jumlah Missing Values per Kolom:")
        st.write(st.session_state.data.isnull().sum())
        
        # Cek Tipe Data
        st.write("Tipe Data per Kolom:")
        st.write(st.session_state.data.dtypes)

        
    
    with tab2:
        # Deteksi Outliers untuk kolom numerik
        st.subheader("Deteksi Outliers")
        numeric_cols = st.session_state.data.select_dtypes(include=[np.number]).columns
        numeric_cols = st.session_state.data.select_dtypes(include=[np.number]).columns.tolist()

        # Hilangkan kolom kategorikal biner (0/1)
        to_remove = ["Hypertension"]

        numeric_cols = [col for col in numeric_cols if col not in to_remove]
        selected_col = st.selectbox("Pilih Kolom untuk Deteksi Outliers", numeric_cols)
        
        if st.button("Deteksi Outliers"):
            Q1 = st.session_state.data[selected_col].quantile(0.25)
            Q3 = st.session_state.data[selected_col].quantile(0.75)
            IQR = Q3 - Q1
            outliers = st.session_state.data[(st.session_state.data[selected_col] < (Q1 - 1.5 * IQR)) | 
                                           (st.session_state.data[selected_col] > (Q3 + 1.5 * IQR))]
            st.write(f"Jumlah outliers pada kolom {selected_col}: {len(outliers)}")
            if len(outliers) > 0:
                st.write("Data Outliers:")
                st.dataframe(outliers)
        
        st.subheader("Penanganan Missing Values")
        missing_method = st.selectbox(
            "Pilih Metode Pengisian Missing Values",
            ["Mean", "Median", "Mode", "Hapus Baris"]
        )
        
        if st.button("Tangani Missing Values"):
            if missing_method == "Mean":
                st.session_state.data = st.session_state.data.fillna(
                    st.session_state.data.mean(numeric_only=True)
                )
            elif missing_method == "Median":
                st.session_state.data = st.session_state.data.fillna(
                    st.session_state.data.median(numeric_only=True)
                )
            elif missing_method == "Mode":
                st.session_state.data = st.session_state.data.fillna(
                    st.session_state.data.mode().iloc[0]
                )
            else:
                st.session_state.data = st.session_state.data.dropna()
                
            st.write("Data Setelah Penanganan Missing Values:")
            st.dataframe(st.session_state.data)

        # Hapus Kolom
        st.subheader("Penghapusan Kolom")
        columns_to_drop = st.multiselect(
            "Pilih Kolom yang Ingin Dihapus",
            st.session_state.data.columns
        )
        
        if st.button("Hapus Kolom yang Dipilih"):
            if columns_to_drop:
                st.session_state.data.drop(columns=columns_to_drop, inplace=True)
                st.write(f"Kolom yang dihapus: {', '.join(columns_to_drop)}")
                st.write("Data Setelah Kolom Dihapus:")
                st.dataframe(st.session_state.data)
            else:
                st.warning("Pilih kolom yang ingin dihapus terlebih dahulu.")

        st.write("")
        st.write("")
        st.write("")

    with tab3:
        st.subheader("Split numeric dan categoric")
        if st.button("Split"):
            # Memisahkan fitur berdasarkan jumlah nilai unik
            col = list(st.session_state.data.columns)
            categorical_features = []
            numerical_features = []
            
            for i in col:
                if len(st.session_state.data[i].unique()) > 6:
                    numerical_features.append(i)
                else:
                    categorical_features.append(i)
            
            # Paksa kolom tertentu dianggap kategorikal
            forced_categorical = ["Hypertension"]
            for col_force in forced_categorical:
                if col_force in numerical_features:
                     numerical_features.remove(col_force)
                if col_force not in categorical_features:
                     categorical_features.append(col_force)

            st.session_state.numerical_features = numerical_features
            st.session_state.categorical_features = categorical_features
            
            # Menampilkan hasil pembagian
            st.subheader("Hasil Identifikasi Fitur:")
            st.write("Fitur Kategorikal:", *categorical_features)
            st.write("Fitur Numerikal:", *numerical_features)
            
            # Menampilkan data untuk masing-masing fitur
            if numerical_features:
                st.subheader("Data Numerikal:")
                st.dataframe(st.session_state.data[numerical_features])
            
            if categorical_features:
                st.subheader("Data Kategorikal:")
                st.dataframe(st.session_state.data[categorical_features])
        
        if st.button("simpan"):
            try:
                # Kode split data yang sudah ada
                st.session_state.data_preprocessed = True
            except Exception as e:
                st.error(f"Error: {e}")

    
        st.subheader("Label Encoding Fitur Kategorikal")   
        if st.button("Yes"):
            try:
                from sklearn.preprocessing import LabelEncoder
                le = LabelEncoder()
                
                # Buat copy dari data
                df_encoded = st.session_state.data.copy(deep=True)
                
                # Lakukan label encoding untuk setiap fitur kategorikal
                if st.session_state.categorical_features:
                    for col in st.session_state.categorical_features:
                        df_encoded[col] = le.fit_transform(df_encoded[col])
                    
                    st.write("Data Setelah Label Encoding:")
                    st.dataframe(df_encoded)
                    
                    # Update session state data
                    st.session_state.data = df_encoded
                    
                    # Tampilkan perbandingan nilai sebelum dan sesudah encoding
                    st.write("Perbandingan Nilai Sebelum dan Sesudah Encoding:")
                    for col in st.session_state.categorical_features:
                        st.write(f"\nKolom: {col}")
                        unique_values = st.session_state.data[col].unique()
                        st.write("Nilai unik:", unique_values)
                else:
                    st.warning("Tidak ada fitur kategorikal yang teridentifikasi. Silakan lakukan identifikasi fitur terlebih dahulu.")
                    
            except Exception as e:
                st.error(f"Terjadi kesalahan saat melakukan label encoding: {e}")

        if st.button("Simpan"):
            try:
                # Kode encoding yang sudah ada
                st.session_state.data_encoded = True
            except Exception as e:
                st.error(f"Error: {e}")

                
else:
    st.warning("Silakan unggah file pada menu Input terlebih dahulu.")