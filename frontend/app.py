import os

import streamlit as st
import requests

# 1. Page Configuration
st.set_page_config(page_title="Insurance Premium Predictor", page_icon="🏥", layout="wide")

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000").rstrip("/") + "/predict"

st.title("🏥 Insurance Premium Category Predictor")
st.write("Enter the user details below to predict their insurance premium category.")
st.divider()

# 2. Form Layout
with st.form("prediction_form"):
    col1, col2, col3 = st.columns(3)
    
    with col1:
        age = st.number_input("Age", min_value=18, max_value=100, value=30)
        bmi = st.number_input("BMI", min_value=10.0, max_value=60.0, value=25.0)
    with col2:
        sex = st.selectbox("Gender", ["male", "female"])
        children = st.number_input("Number of Children", min_value=0, max_value=10, value=0)
    with col3:
        smoker = st.selectbox("Are you a smoker?", ["no", "yes"])
        region = st.selectbox("Region", ["southwest", "southeast", "northwest", "northeast"])
    
    submit_button = st.form_submit_button(label="Predict Premium Category")

# 3. Result Logic
if submit_button:
    payload = {
        "age": age, "sex": sex, "bmi": bmi, 
        "children": children, "smoker": smoker, "region": region
    }
    
    try:
        with st.spinner("Calculating prediction..."):
            response = requests.post(API_URL, json=payload)
            
        if response.status_code == 200:
            result = response.json()
            
            prediction = result.get("predicted_category")
            confidence = result.get("confidence")
            probabilities = result.get("class_probabilities")
            
            st.success("✅ Prediction Successful!")
            st.write("---")
            
            # 2 Columns for Result
            col_res1, col_res2 = st.columns(2)
            
            with col_res1:
                st.markdown("### 🎯 Predicted Category")
                if prediction == "High":
                    st.error(f"## **{prediction}** 🔴")
                elif prediction == "Medium":
                    st.warning(f"## **{prediction}** 🟡")
                else:
                    st.info(f"## **{prediction}** 🟢")
                
                st.markdown(f"**Confidence Score:** {confidence * 100:.2f}%")
            
            with col_res2:
                st.markdown("### 📊 Class Probabilities")
                for cls, prob in probabilities.items():
                    st.write(f"**{cls}**: {prob * 100:.2f}%")
                    st.progress(float(prob))
                    
        else:
            st.error(f"Error from API: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        st.error("Connection Error: Make sure your FastAPI backend is running on http://127.0.0.1:8000")