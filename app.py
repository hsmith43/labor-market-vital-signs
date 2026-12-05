import streamlit as st
import pandas as pd

# Dashboard title and introduction
st.title("The Labor Market's Vital Signs")

st.write("An interactive health check of the U.S. labor market using Bureau of Labor Statistics data.")

# Loading the historical market data
df = pd.read_csv("labor_market_data.csv")

st.dataframe(df)
