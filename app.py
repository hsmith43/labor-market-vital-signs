import streamlit as st
import pandas as pd

# Configuring the dashboard layout
st.set_page_config(
    page_title="The Labor Market's Vital Signs",
    layout="wide"
)

# Dashboard title and introduction
st.title("The Labor Market's Vital Signs")

st.write("An interactive health check of the U.S. labor market using Bureau of Labor Statistics data.")

# Loading the historical market data
df = pd.read_csv("labor_market_data.csv")

# Converting the Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

st.dataframe(df)
