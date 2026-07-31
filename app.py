import streamlit as st
import pandas as pd
import joblib

model = joblib.load("fraud_detection_model1.pkl")

feature_names = joblib.load("model_columns.pkl")

#design 
st.sidebar.title("Project Information")

st.sidebar.write("""
**Model:** XGBoost Classifier

**Problem Type:** Binary Classification

**Target:** Fraud Detection

**Features:** 10

**Algorithm:** XGBoost
""")

st.sidebar.success("Model Performance")

st.sidebar.write("""
Accuracy : 99.82%

Precision : 1.00

Recall : 0.98

F1-Score : 0.99

ROC-AUC : 0.9999
""")


st.set_page_config(
    page_title = "Online Fraud Detection",
    layout = "centered"
)

st.title = ("Online Fraud Detection")

st.write(
    "This application predicts whether an online payment transaction is **Fraudulent** or **Legitimate** using a trained XGBoost model."
)

transaction_type = st.selectbox(
    "Transaction Type",
    (
        "CASH_IN",
        "CASH_OUT",
        "DEBIT",
        "PAYMENT",
        "TRANSFER"
    )
)

step = st.number_input("Step(Hour)", min_value=1,value=1)

amount = st.number_input("Transaction Amount", min_value=0.0)

oldbalanceOrg = st.number_input("Old Sender Balance", min_value=0.0)

newbalanceOrig = st.number_input("New Sender Balance", min_value=0.0)

oldbalanceDest = st.number_input("Old Receiver Balance", min_value=0.0)

newbalanceDest = st.number_input("New Receiver Balance", min_value=0.0)


input_data = {
    "step": step,
    "amount": amount,
    "oldbalanceOrg": oldbalanceOrg,
    "newbalanceOrig": newbalanceOrig,
    "oldbalanceDest": oldbalanceDest,
    "newbalanceDest": newbalanceDest,
    "type_CASH_OUT": 0,
    "type_DEBIT": 0,
    "type_PAYMENT": 0,
    "type_TRANSFER": 0
}


if transaction_type == "CASH_OUT":
    input_data["type_CASH_OUT"] = 1

elif transaction_type == "DEBIT":
    input_data["type_DEBIT"] = 1

elif transaction_type == "PAYMENT":
    input_data["type_PAYMENT"] = 1

elif transaction_type == "TRANSFER":
    input_data["type_TRANSFER"] = 1

# If CASH_IN is selected, all dummy variables remain 0.

input_df = pd.DataFrame([input_data])

input_df = input_df[feature_names]

if st.button("Predict Fraud"):

    prediction = model.predict(input_df)[0]

    probability = model.predict_proba(input_df)[0][1]

    if prediction == 1:
        st.error(" Fraudulent Transaction Detected!")

    else:
        st.success(" Legitimate Transaction")

    st.write(f"Fraud Probability: **{probability:.2%}**")