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

# Identifying the most recent reporting month
latestDate = df["Date"].max()

# Filtering the data to the most recent reporting month
latestData = df[df["Date"] == latestDate]

# Displaying the most recent reporting month
st.subheader("Latest Labor Market Indicators")
st.write(latestDate.strftime("%B %Y"))

# Retrieving the latest unemployment rate
unemployment = latestData[latestData["Indicator"] == "Unemployment Rate"]

st.metric("Unemployment Rate", str(unemployment["Value"].iloc[0]) + "%")

st.dataframe(latestData)

st.dataframe(df)
