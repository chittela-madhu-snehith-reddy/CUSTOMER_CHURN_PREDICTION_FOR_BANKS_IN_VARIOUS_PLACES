import streamlit as st
import pandas as pd
import numpy as np
import pickle
from tensorflow.keras.models import load_model

# 1. Load the trained assets
@st.cache_resource
def load_assets():
    model = load_model('model.h5')
    with open('label_encode_gender.pkl', 'rb') as file:
        label_encode_gender = pickle.load(file)
    with open('ohe.pkl', 'rb') as file:
        ohe = pickle.load(file)
    with open('scalar.pkl', 'rb') as file:
        scalar = pickle.load(file)
    return model, label_encode_gender, ohe, scalar

try:
    model, label_encode_gender, ohe, scalar = load_assets()
except Exception as e:
    st.error(f"Error loading assets. Please run the training cells first! Error: {e}")
    st.stop()

# 2. UI Layout
st.title("Customer Churn Prediction App")
st.write("Enter customer details below to predict the probability of churn.")

# Input fields
credit_score = st.number_input("Credit Score", min_value=300, max_value=850, value=600)
geography = st.selectbox("Geography", ["France", "Germany", "Spain"])
gender = st.selectbox("Gender", ["Female", "Male"])
age = st.slider("Age", 18, 100, 40)
tenure = st.slider("Tenure (Years)", 0, 10, 5)
balance = st.number_input("Balance ($)", min_value=0.0, value=0.0, step=500.0)
num_of_products = st.slider("Number of Products", 1, 4, 1)
has_cr_card = st.selectbox("Has Credit Card?", ["Yes", "No"])
is_active_member = st.selectbox("Is Active Member?", ["Yes", "No"])
est_salary = st.number_input("Estimated Salary ($)", min_value=0.0, value=50000.0, step=1000.0)

# 3. Preprocess Input
encoded_gender = label_encode_gender.transform([gender])[0]

geo_df = pd.DataFrame([[geography]], columns=['Geography'])
geo_encoded = ohe.transform(geo_df)
geo_encoded_df = pd.DataFrame(geo_encoded, columns=ohe.get_feature_names_out(['Geography']))

input_df = pd.DataFrame([{
    'CreditScore': credit_score,
    'Gender': encoded_gender,
    'Age': age,
    'Tenure': tenure,
    'Balance': balance,
    'NumOfProducts': num_of_products,
    'HasCrCard': 1 if has_cr_card == "Yes" else 0,
    'IsActiveMember': 1 if is_active_member == "Yes" else 0,
    'EstimatedSalary': est_salary
}])

final_input_df = pd.concat([input_df, geo_encoded_df], axis=1)

# Match the scaling columns exactly
expected_columns = [
    'CreditScore', 'Gender', 'Age', 'Tenure', 'Balance', 'NumOfProducts',
    'HasCrCard', 'IsActiveMember', 'EstimatedSalary', 
    'Geography_France', 'Geography_Germany', 'Geography_Spain'
]
final_input_df = final_input_df[expected_columns]

# Standardize
final_input_scaled = scalar.transform(final_input_df)

# 4. Predict & Display
if st.button("Predict Churn"):
    prediction = model.predict(final_input_scaled)
    prediction_probability = float(prediction[0][0])
    
    st.subheader(f"Churn Probability: {prediction_probability:.2%}")
    if prediction_probability > 0.5:
        st.error("The customer is likely to exit (churn).")
    else:
        st.success("The customer is likely to stay.")
