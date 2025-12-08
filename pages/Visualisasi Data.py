import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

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

st.title("Visualisasi Data")

if "data" not in st.session_state:
    st.session_state.data = None

# ========================
#  DEFINISI KOLOM
# ========================

numerical_features = [
    "Age",
    "Average Glucose Level",
    "Body Mass Index (BMI)"
]

categorical_features = [
    "Gender",
    "Smoking Status",
    "Alcohol Intake",
    "Stroke History",
    "Family History of Stroke",
    "Heart Disease",
    "Hypertension"
]

# Mapping kategori
categorical_mappings = {
    "Gender": {1: "Male", 0: "Female"},
    "Heart Disease": {1: "Yes", 0: "No"},
    "Hypertension": {1: "Yes", 0: "No"},
    "Stroke History": {1: "Yes", 0: "No"},
    "Family History of Stroke": {1: "Yes", 0: "No"},
    "Smoking Status": {0: "Non-smoker", 1: "Formerly Smoked", 2: "Currently Smokes"},
    "Alcohol Intake": {0: "Never", 1: "Rarely", 2: "Social Drinker", 3: "Frequently Drinker"},
}

# ========================
#  MAIN TABS
# ========================
if st.session_state.data is not None:

    tab1, tab2, tab3, tab4 = st.tabs([
        "Visualisasi Umum",
        "Visualisasi Kategorikal",
        "Visualisasi Numerikal",
        "Numerikal vs Kategorikal"
    ])

    # =====================================================
    #   TAB 1 — VISUALISASI UMUM NUMERIK
    # =====================================================
    with tab1:
        st.subheader("Visualisasi Data Numerik")

        numeric_columns = numerical_features

        if numeric_columns:
            x_axis = st.selectbox("Pilih Kolom X", numeric_columns)
            y_axis = st.selectbox("Pilih Kolom Y", numeric_columns)
            chart_type = st.radio("Jenis Grafik", ["Scatter Plot", "Bar Chart", "Line Chart"])

            if st.button("Tampilkan Grafik Umum"):
                fig, ax = plt.subplots(figsize=(10, 5))

                if chart_type == "Scatter Plot":
                    sns.scatterplot(x=st.session_state.data[x_axis],
                                    y=st.session_state.data[y_axis], ax=ax)

                elif chart_type == "Bar Chart":
                    sns.barplot(x=st.session_state.data[x_axis],
                                y=st.session_state.data[y_axis], ax=ax)

                elif chart_type == "Line Chart":
                    sns.lineplot(x=st.session_state.data[x_axis],
                                 y=st.session_state.data[y_axis], ax=ax)

                ax.set_title(f"{chart_type} — {x_axis} vs {y_axis}")
                st.pyplot(fig)

    # =====================================================
    #   TAB 2 — VISUALISASI KATEGORIKAL
    # =====================================================
    with tab2:
        st.subheader("Visualisasi Fitur Kategorikal")

        selected_cats = st.multiselect(
            "Pilih Kolom Kategorikal",
            categorical_features,
            default=[categorical_features[0]]
        )

        if selected_cats and st.button("Tampilkan Grafik Kategorikal"):

            # Mapping label kategorikal
            plot_data = st.session_state.data.copy()
            for col, mapping in categorical_mappings.items():
                if col in plot_data.columns:
                    plot_data[col] = plot_data[col].map(mapping)

            n_cols = 2
            n_rows = (len(selected_cats) + 1) // 2
            fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, n_rows * 5))

            axes = axes.ravel()

            for idx, col in enumerate(selected_cats):

                sns.countplot(
                    data=plot_data,
                    x=col,
                    hue="Diagnosis",
                    ax=axes[idx]
                )

                axes[idx].set_title(f"{col} vs Diagnosis")
                axes[idx].tick_params(axis='x', rotation=30)

                for container in axes[idx].containers:
                    axes[idx].bar_label(container)

            # Hapus plot kosong
            for i in range(len(selected_cats), len(axes)):
                fig.delaxes(axes[i])

            st.pyplot(fig)

    # =====================================================
    #   TAB 3 — VISUALISASI NUMERIK
    # =====================================================
    with tab3:
        st.subheader("Visualisasi Data Numerik")

        selected_nums = st.multiselect(
            "Pilih Fitur Numerik",
            numerical_features,
            default=[numerical_features[0]]
        )

        if selected_nums and st.button("Tampilkan Grafik Numerik"):

            plot_data = st.session_state.data.copy()

            fig, axes = plt.subplots(len(selected_nums), 1, figsize=(10, 6 * len(selected_nums)))

            if len(selected_nums) == 1:
                axes = [axes]

            for idx, feature in enumerate(selected_nums):

                sns.histplot(
                    data=plot_data,
                    x=feature,
                    hue="Diagnosis",
                    kde=True,
                    ax=axes[idx]
                )

                axes[idx].set_title(f"{feature} Distribution")
                axes[idx].tick_params(axis='x', rotation=20)

            st.pyplot(fig)

    # =====================================================
    #   TAB 4 — NUMERIK VS KATEGORIKAL
    # =====================================================
    with tab4:
        st.subheader("Numerikal vs Kategorikal")

        selected_cat = st.selectbox("Pilih Fitur Kategorikal", categorical_features)
        selected_nums = st.multiselect("Pilih Fitur Numerik (max 3)",
                                       numerical_features,
                                       default=numerical_features[:2],
                                       max_selections=3)

        if selected_cat and selected_nums and st.button("Tampilkan Visualisasi"):

            plot_data = st.session_state.data.copy()

            for col, mapping in categorical_mappings.items():
                if col in plot_data.columns:
                    plot_data[col] = plot_data[col].map(mapping)

            fig, axes = plt.subplots(1, len(selected_nums), figsize=(6 * len(selected_nums), 5))

            if len(selected_nums) == 1:
                axes = [axes]

            for i, numerical in enumerate(selected_nums):

                sns.boxplot(
                    data=plot_data,
                    x=selected_cat,
                    y=numerical,
                    hue="Diagnosis",
                    ax=axes[i]
                )

                axes[i].set_title(f"{numerical} vs {selected_cat}")
                axes[i].tick_params(axis='x', rotation=20)

            st.pyplot(fig)

else:
    st.warning("Silakan unggah file pada menu Input terlebih dahulu.")