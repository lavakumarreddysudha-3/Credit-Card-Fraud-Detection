import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

st.title("Credit Card Fraud Detection")
st.write("By Sudha Lava Kumar Reddy")
st.write("Upload a transaction CSV or use sample prediction")

# Load dataset if available in GitHub
try:
    df = pd.read_csv("creditcard.csv")
    X = df.drop("Class", axis=1)
    y = df["Class"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    st.success(f"Model trained. Accuracy: {model.score(X_test, y_test):.4f}")
    feature_names = list(X.columns)
except:
    st.warning("creditcard.csv not found. Demo mode ON")
    # Demo model with dummy data
    np.random.seed(42)
    X_dummy = np.random.randn(1000, 30)
    y_dummy = (np.random.rand(1000) > 0.95).astype(int)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_dummy, y_dummy)
    feature_names = ["Time"] + [f"V{i}" for i in range(1, 29)] + ["Amount"]

st.subheader("Check One Transaction")
amount = st.number_input("Transaction Amount", min_value=0.0, value=100.0)
time_val = st.number_input("Time", min_value=0.0, value=1000.0)

if st.button("Predict Fraud or Not"):
    # V1-V28 ni 0 ga teeskuntunnam demo kosam
    input_data = [time_val] + [0]*28 + [amount]
    prediction = model.predict([input_data])[0]
    prob = model.predict_proba([input_data])[0][1]
    
    if prediction == 1:
        st.error(f"FRAUD Transaction! Probability: {prob:.2%}")
    else:
        st.success(f"Normal Transaction. Fraud Probability: {prob:.2%}")

st.subheader("Upload CSV File")
uploaded = st.file_uploader("Upload CSV", type="csv")
if uploaded:
    data = pd.read_csv(uploaded)
    st.dataframe(data.head())
    if "Class" in data.columns:
        data = data.drop("Class", axis=1)
    preds = model.predict(data)
    st.write("Total Fraud Found:", int(sum(preds)))
    st.write("Total Normal:", int(len(preds) - sum(preds)))
