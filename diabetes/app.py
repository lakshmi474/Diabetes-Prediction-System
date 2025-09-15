import streamlit as st
import requests

st.title("💉 Diabetes Prediction App")
st.write("Enter patient details below to predict the risk of diabetes.")

# Input fields
pregnancies = st.number_input("Pregnancies", min_value=0, max_value=20, value=1)
glucose = st.number_input("Glucose", min_value=0, max_value=300, value=120)
blood_pressure = st.number_input("Blood Pressure", min_value=0, max_value=200, value=70)
skin_thickness = st.number_input("Skin Thickness", min_value=0, max_value=100, value=20)
insulin = st.number_input("Insulin", min_value=0, max_value=900, value=85)
bmi = st.number_input("BMI", min_value=0.0, max_value=70.0, value=30.0)
dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=3.0, value=0.5, format="%.3f")
age = st.number_input("Age", min_value=1, max_value=120, value=25)

# Predict button
if st.button("Predict Diabetes Risk"):
    # Prepare data payload
    data = {
        "Pregnancies": pregnancies,
        "Glucose": glucose,
        "BloodPressure": blood_pressure,
        "SkinThickness": skin_thickness,
        "Insulin": insulin,
        "BMI": bmi,
        "DiabetesPedigreeFunction": dpf,
        "Age": age
    }

    # Send request to FastAPI
    try:
        response = requests.post("http://127.0.0.1:8000/predict", json=data)
        if response.status_code == 200:
            result = response.json()
            if result['prediction'] == 1:
                st.error(f"⚠️ High Risk of Diabetes Detected.\nProbability: {result['probability']:.2f}")
            else:
                st.success(f"✅ No Diabetes Detected.\nProbability: {result['probability']:.2f}")
        else:
            st.error("❌ Error: Failed to get a valid response from the backend.")
    except Exception as e:
        st.error(f"❌ Exception occurred: {e}")
