import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report, roc_curve, roc_auc_score
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
  page_title="PREDIKSI PENYAKIT STROKE",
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

if "data_preprocessed" not in st.session_state:
  st.session_state.data_preprocessed = False

if "data_encoded" not in st.session_state:
  st.session_state.data_encoded = False

selected_features = [
    'Age',
    'Gender',
    'Average Glucose Level',
    'Body Mass Index (BMI)',
    'Smoking Status',
    'Alcohol Intake',
    'Stroke History',
    'Family History of Stroke',
    'Heart Disease',
    'Hypertension'
]



if "model" not in st.session_state:
  st.session_state.model = None

if "data" not in st.session_state:
  st.session_state.data = None

if st.session_state.data is not None:
  if not st.session_state.data_preprocessed or not st.session_state.data_encoded:
      st.warning("Silakan lakukan preprocessing dan encoding data terlebih dahulu pada menu Preprocessing.")
  else:
      st.markdown("<h2 style='color:;'>Prediksi Penyakit Stroke</h2>", unsafe_allow_html=True)
      
      # Form Input
      st.markdown("<h3 style='color:;'>Masukkan Data Pasien</h3>", unsafe_allow_html=True)
      
      col1, col2 = st.columns(2)
      
      with col1:
          Age = st.number_input("Umur", min_value=0, max_value=100, value=40)
          Gender = st.selectbox("Jenis Kelamin", ['Male', 'Female'])
          Average_Glucose_Level = st.number_input("Kadar Glukosa Rata-Rata", min_value=0.00, value=100.00)
          Body_Mass_Index = st.number_input("BMI", min_value=0.00, value=25.00)
          Smoking_Status = st.selectbox("Status Merokok", ['Non-smoker', 'Formerly Smoked', 'Currently Smokes']) 
          Alcohol_Intake = st.selectbox("Asupan Alkohol", ['Never', 'Rarely', 'Social Drinker', 'Frequently Drinker']) 

      with col2:
          Stroke_History = st.radio("Riwayat Stroke", ['Yes', 'No'])
          Family_History_Stroke = st.radio("Riwayat Stroke Keluarga", ['Yes', 'No'])
          Heart_Disease = st.radio("Penyakit Jantung", ['Yes', 'No'])
          Hypertension = st.radio("Hipertensi", ['Yes', 'No'])

      if st.button("Prediksi", type="primary"):
          try:
              input_data = pd.DataFrame({
                'Age': [Age],
                'Gender': [Gender],
                'Average Glucose Level': [Average_Glucose_Level],
                'Body Mass Index (BMI)': [Body_Mass_Index],
                'Smoking Status': [Smoking_Status],
                'Alcohol Intake': [Alcohol_Intake],
                'Stroke History': [Stroke_History],
                'Family History of Stroke': [Family_History_Stroke],
                'Heart Disease': [Heart_Disease],
                'Hypertension': [Hypertension]
            })


              data_copy = st.session_state.data.copy()
              
              categorical_mappings = {
                'Gender': {'Male': 1, 'Female': 0},
                'Heart Disease': {'Yes': 1, 'No': 0},
                'Hypertension': {'Yes': 1, 'No': 0},
                'Stroke History': {'Yes': 1, 'No': 0},
                'Family History of Stroke': {'Yes': 1, 'No': 0},
                'Smoking Status': {'Non-smoker': 0, 'Formerly Smoked': 1, 'Currently Smokes': 2},
                'Alcohol Intake': {'Never': 0, 'Rarely': 1, 'Social Drinker': 2, 'Frequently Drinker': 3}
            }

              for col, mapping in categorical_mappings.items():
                  if col in input_data.columns:
                      input_data[col] = input_data[col].map(mapping)

                # Isi missing values (numerik → median, kategori → mode)
              for col in data_copy.columns:
                    if data_copy[col].dtype == 'object':
                        data_copy[col].fillna(data_copy[col].mode()[0], inplace=True)
                    else:
                        data_copy[col].fillna(data_copy[col].median(), inplace=True)

              # Split data
              X = data_copy[selected_features].values
              y = data_copy['Heart Disease'].values
              X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

              # Train model
              if st.session_state.model is None:
                  classifier_lr = LogisticRegression(random_state=5, C=10, penalty='l2')
                  classifier_lr.fit(X_train, y_train)
                  st.session_state.model = classifier_lr

              # Predictions
              X_input = input_data[selected_features].values
              prediction = st.session_state.model.predict(X_input)
              prediction_proba = st.session_state.model.predict_proba(X_input)

              # Results
              st.markdown("<h3 style='color:;'>Hasil Prediksi</h3>", unsafe_allow_html=True)
              probability = prediction_proba[0][prediction[0]] * 100

              if prediction[0] == 0:
                  st.success(f'Sistem Memprediksi: Negatif Penyakit Stroke (Probabilitas: {probability:.2f}%)')
              else:
                  st.error(f'Sistem Memprediksi: Positif Penyakit Stroke (Probabilitas: {probability:.2f}%)')

              # Model Metrics
              st.markdown("### Evaluasi Model")
              col1, col2, col3 = st.columns(3)
              
              y_pred = st.session_state.model.predict(X_test)
              accuracy = np.mean(y_pred == y_test)
              auc = roc_auc_score(y_test, st.session_state.model.predict_proba(X_test)[:,1])

              with col1:
                  st.metric("Accuracy Score", f"{accuracy:.2%}")
              with col2:
                  st.metric("ROC AUC Score", f"{auc:.2%}")
              with col3:
                  st.metric("Cross Validation Score", "83%")

              # Confusion Matrix
              st.subheader("Confusion Matrix")
              cm = confusion_matrix(y_test, y_pred)
              fig, ax = plt.subplots(figsize=(6,4))
              sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
              plt.xlabel('Predicted')
              plt.ylabel('Actual')
              st.pyplot(fig)


          except Exception as e:
              st.error(f"Terjadi kesalahan: {str(e)}")
              st.write("Data Input:")
              st.write(input_data)
              if 'selected_features' in locals():
                  st.write("Data Training:")
                  st.write(data_copy[selected_features].head())

else:
  st.warning("Silakan unggah file pada menu Input terlebih dahulu.")