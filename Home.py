import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image

st.set_page_config(
   page_title="PREDIKSI RISIKO PENYAKIT STROKE",
   page_icon="📈",
)

# Sidebar menu
menu_items = {
   "🏠 Home": "home",
   "📥 Input Data": "Input data",
   "🔄 Preprocessing": "Preprocessing Data", 
   "🧪 Test Data": "Test Data",
   "📊 Visualisasi": "Visualisasi Data"
}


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

# Main content
st.markdown("<h1 style='text-align: center;'>PREDIKSI RISIKO PENYAKIT STROKE</h1>", unsafe_allow_html=True)


image = Image.open("image/stroke.jpg")
st.image(image)

st.text("")

st.markdown("""
<p style='text-align: justify; text-justify: inter-word;'>
Aplikasi prediksi risiko stroke berbasis Classification (Logistic Regression) dengan fitur preprocessing otomatis dan visualisasi data interaktif untuk mendukung keputusan medis. Sistem ini dirancang agar pengguna dapat memahami hasil prediksi dengan lebih mudah dan informatif.
</p>
""", unsafe_allow_html=True)

st.text("")
if st.button("🔍 Mulai Analisis"):
    st.switch_page("pages/Input_Data.py")