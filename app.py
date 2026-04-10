import pickle
with open('car_price_model.pkl', 'rb') as f:
    model = pickle.load(f)
    
import streamlit as st
import pandas as pd
import numpy as np


st.title("Car Price Prediction App 🚗")

# Input fields
company = st.selectbox("Company", ['Maruti', 'Hyundai', 'Honda', 'Toyota', 'Ford'])
year = st.number_input("Year", min_value=1990, max_value=2025, value=2020)
kms_driven = st.number_input("Kilometers Driven", min_value=0, max_value=500000, step=1000)
fuel_type = st.selectbox("Fuel Type", ['Petrol', 'Diesel', 'CNG'])

# When the user clicks the Predict button
if st.button("Predict Price"):
    # Create a DataFrame with single row
    input_df = pd.DataFrame([[company, year, kms_driven, fuel_type]],columns=['company', 'year', 'kms_driven', 'fuel_type'])

    # Predict using loaded model
    prediction = model.predict(input_df)[0]
    st.success(f"Estimated Price: ₹{prediction:,.2f}")
