import streamlit as st
import pandas as pd
import pickle

# Load the trained model
with open("crop.pkl", "rb") as f:
    model = pickle.load(f)

st.title("🌾 Crop Recommendation System")

st.write("Enter soil and climate conditions to get the best crop suggestion!")

# User inputs
N = st.number_input("Nitrogen (N)", 0, 200)
P = st.number_input("Phosphorus (P)", 0, 200)
K = st.number_input("Potassium (K)", 0, 200)
temperature = st.number_input("Temperature (°C)", 0.0, 50.0)
humidity = st.number_input("Humidity (%)", 0.0, 100.0)
ph = st.number_input("pH", 0.0, 14.0)
rainfall = st.number_input("Rainfall (mm)", 0.0, 500.0)

if st.button("Predict Crop"):
    input_data = pd.DataFrame([[N, P, K, temperature, humidity, ph, rainfall]],
                              columns=['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall'])
    prediction = model.predict(input_data)[0]
    st.success(f"🌱 Recommended Crop: **{prediction}**")
