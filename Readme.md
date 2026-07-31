# 💳 Online Payment Fraud Detection using Machine Learning

## 📌 Project Overview

Online payment fraud has become a major challenge for financial institutions and digital payment platforms. This project develops a Machine Learning-based fraud detection system capable of identifying fraudulent transactions with high accuracy.

The objective is to build an end-to-end fraud detection solution that analyzes transaction details, predicts fraudulent activities, and provides real-time predictions through a Streamlit web application.

---

## 🎯 Objectives

- Detect fraudulent online payment transactions.
- Improve transaction security.
- Reduce financial losses caused by fraud.
- Compare multiple machine learning models.
- Deploy the final model as a web application.

---

## 📊 Dataset Information

- **Total Transactions:** 11,142
- **Features:** 10
- **Target Variable:** `isFraud`
- **Problem Type:** Binary Classification

### Features Used

| Feature | Description |
|----------|-------------|
| step | Transaction time (hour) |
| amount | Transaction amount |
| oldbalanceOrg | Sender balance before transaction |
| newbalanceOrig | Sender balance after transaction |
| oldbalanceDest | Receiver balance before transaction |
| newbalanceDest | Receiver balance after transaction |
| type_CASH_OUT | Cash-Out transaction |
| type_DEBIT | Debit transaction |
| type_PAYMENT | Payment transaction |
| type_TRANSFER | Transfer transaction |

---

## 🔍 Exploratory Data Analysis (EDA)

Performed exploratory analysis to understand transaction patterns.

### Analysis Performed

- Missing value analysis
- Duplicate value analysis
- Fraud distribution
- Transaction type distribution
- Histograms
- Count plots
- Correlation analysis

---

## ⚙️ Data Preprocessing

- Removed unnecessary customer ID columns.
- Applied One-Hot Encoding for transaction type.
- Selected relevant numerical features.
- Split dataset into 80% training and 20% testing.
- Saved feature names for deployment consistency.

---

## 🤖 Machine Learning Models

The following models were evaluated:

- Logistic Regression
- Decision Tree Classifier
- XGBoost Classifier

Hyperparameter tuning was performed using **RandomizedSearchCV**.

---

## 🏆 Final Model Performance

**Selected Model:** Tuned XGBoost Classifier

| Metric | Score |
|---------|-------|
| Accuracy | 99.82% |
| Precision | 1.00 |
| Recall | 0.98 |
| F1-Score | 0.99 |
| ROC-AUC | ~0.9999 |

---

## 📈 Business Impact

This solution can help financial institutions by:

- Detecting fraudulent transactions in real time.
- Reducing financial losses.
- Improving customer trust.
- Supporting automated fraud monitoring.

---

## 🖥️ Streamlit Application

The project includes a Streamlit web application where users can:

- Enter transaction details.
- Predict whether a transaction is Fraudulent or Legitimate.
- View fraud probability instantly.

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Joblib
- Streamlit

---

## 📁 Project Structure

```
Fraud_Detection_Project/
│
├── app.py
├── Fraud_Detection.ipynb
├── fraud_detection_xgboost.pkl
├── model_columns.pkl
├── requirements.txt
├── README.md
├── dataset.csv
└── screenshots/
```

---

## 🚀 Installation

Clone the repository

```bash
git clone <repository-link>
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the Streamlit application

```bash
streamlit run app.py
```

---

## 📌 Future Enhancements

- Deep Learning-based fraud detection
- Real-time API integration
- Cloud deployment (AWS/Azure/GCP)
- Explainable AI using SHAP
- Continuous model retraining

---

## 👨‍💻 Author

**Mohd Sunayyan Momin**

PGD in Data Science & Artificial Intelligence

Boston Institute of Analytics

---

## ⭐ Acknowledgement

This project was developed for academic learning and portfolio purposes to demonstrate an end-to-end Machine Learning workflow for fraud detection.
