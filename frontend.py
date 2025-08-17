import streamlit as st
import requests

st.title("🏥 Insurance Charges Prediction")

# API endpoint
API_URL = "http://127.0.0.1:8000/predict"

# User input fields
age = st.number_input("Age", min_value=1, step=1)
bmi = st.number_input("BMI", min_value=1.0, step=0.1)
children = st.number_input("Number of Children", min_value=0, step=1)

sex = st.selectbox("Sex", ["Male", "Female"])
smoker = st.selectbox("Smoker", ["Yes", "No"])
region = st.selectbox("Region", ["northwest", "southeast", "southwest", "northeast"])

# One-hot encoding
sex_male = 1 if sex == "Male" else 0
smoker_yes = 1 if smoker == "Yes" else 0
region_northwest = 1 if region == "northwest" else 0
region_southeast = 1 if region == "southeast" else 0
region_southwest = 1 if region == "southwest" else 0

# Prediction button
if st.button("Predict Insurance Charges"):
    payload = {
        "age": age,
        "bmi": bmi,
        "children": children,
        "sex_male": sex_male,
        "smoker_yes": smoker_yes,
        "region_northwest": region_northwest,
        "region_southeast": region_southeast,
        "region_southwest": region_southwest,
    }

    try:
        response = requests.post(API_URL, json=payload)
        if response.status_code == 200:
            result = response.json()
            st.success(f"💰 Predicted Insurance Charges: ${result['prediction']:.2f}")
        else:
            st.error(f"Error {response.status_code}: {response.json().get('detail')}")
    except Exception as e:
        st.error(f"Failed to connect to API: {e}")
