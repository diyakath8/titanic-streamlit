# app.py

import streamlit as st
import numpy as np
import joblib

# Load the trained model
model = joblib.load('titanic_model.pkl')

# App title
st.title("🚢 Titanic Survival Prediction App")

# Input form
sex = st.selectbox("Sex", ["male", "female"])
age = st.slider("Age", 0, 100, 25)
sibsp = st.number_input("Number of siblings/spouses aboard (SibSp)", 0, 8, 0)
parch = st.number_input("Number of parents/children aboard (Parch)", 0, 6, 0)
pclass = st.selectbox("Passenger Class (1 = 1st, 2 = 2nd, 3 = 3rd)", [1, 2, 3])

# Encode sex
sex_encoded = 1 if sex == "male" else 0

# Combine features into a single array
features = np.array([[sex_encoded, age, sibsp, parch, pclass]])

# Predict button
if st.button("Predict Survival"):
    prediction = model.predict(features)[0]
    if prediction == 1:
        st.success("🎉 Passenger would have SURVIVED!")
    else:
        st.error("💀 Passenger would NOT have survived.")

