import streamlit as st
from tensorflow.keras.models import load_model
import pandas as pd 
import numpy as np
import pickle

st.title("Customer Churn Prediction")
model=load_model("model.h5")
with st.form("churn_features_form"):
    col1, col2 = st.columns(2)
    with col1:
        credit_score = st.number_input("CreditScore", min_value=300, max_value=850, value=650, step=1)
    with col2:
        gender = st.selectbox("Gender", ["Female", "Male"])

    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Age", min_value=18, max_value=100, value=35, step=1)
    with col2:
        tenure = st.slider("Tenure (years)", min_value=0, max_value=10, value=5)

    col1, col2 = st.columns(2)
    with col1:
        balance = st.number_input("Balance", min_value=0.0, value=50000.0, step=500.0, format="%.2f")
    with col2:
        num_of_products = st.selectbox("NumOfProducts", [1, 2, 3, 4], index=0)

    col1, col2 = st.columns(2)
    with col1:
        has_cr_card = st.selectbox("HasCrCard", [0, 1], index=1, format_func=lambda x: "Yes (1)" if x == 1 else "No (0)")
    with col2:
        is_active_member = st.selectbox("IsActiveMember", [0, 1], index=1, format_func=lambda x: "Yes (1)" if x == 1 else "No (0)")

    col1, col2 = st.columns(2)
    with col1:
        estimated_salary = st.number_input("EstimatedSalary", min_value=0.0, value=75000.0, step=500.0, format="%.2f")
    with col2:
        geography = st.selectbox("Geography", ["France", "Germany", "Spain"])

    submitted = st.form_submit_button("Predict", use_container_width=True)

if submitted:
    
    row = {
        "CreditScore": credit_score,
        "Gender": 1 if gender == "Male" else 0,
        "Age": age,
        "Tenure": tenure,
        "Balance": balance,
        "NumOfProducts": num_of_products,
        "HasCrCard": has_cr_card,
        "IsActiveMember": is_active_member,
        "EstimatedSalary": estimated_salary,
        "Geography_France": int(geography == "France"),
        "Geography_Germany": int(geography == "Germany"),
        "Geography_Spain": int(geography == "Spain"),
    }

    features_df = pd.DataFrame([row])

    # Load scaler
    with open("new_scaler.pkl", "rb") as file:
        scaler = pickle.load(file)

    # Scale features
    scaled_features = scaler.transform(features_df)

    # Prediction
    prediction = model.predict(scaled_features, verbose=0)[0][0]

    st.subheader("Prediction Result")

    st.write(f"Raw Probability: {prediction:.6f}")

    if prediction > 0.5:
        st.error("Customer Will Churn")
    else:
        st.success("Customer Will Not Churn")

    st.write(f"Churn Probability: {prediction:.2%}")