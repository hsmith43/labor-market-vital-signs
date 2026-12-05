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

#Creating five columns for the labor market indicators
col1, col2, col3, col4, col5 = st.columns(5)

# Retrieving the latest unemployment rate
unemployment = latestData[latestData["Indicator"] == "Unemployment Rate"]

col1.metric("Unemployment Rate", str(unemployment["Value"].iloc[0]) + "%")

# Retrieving the latest labor force participation rate
participation = latestData[latestData["Indicator"] == "Labor Force Participation Rate"]

col2.metric("Labor Force Participation Rate", str(participation["Value"].iloc[0]) + "%")

# Retrieving the latest employment population ratio
employmentRatio = latestData[latestData["Indicator"] == "Employment Population Ratio"]

col3.metric("Employment Population Ratio", str(employmentRatio["Value"].iloc[0]) + "%")

# Retrieving the latest average hourly earnings
earnings = latestData[latestData["Indicator"] == "Average Hourly Earnings"]

col4.metric("Average Hourly Earnings", "$" + format(earnings["Value"].iloc[0], ".2f"))

# Retrieving the latest total nonfarm employment
employment = latestData[latestData["Indicator"] == "Total Nonfarm Employment"]

col5.metric("Total Nonfarm Employment", format(employment["Value"].iloc[0] / 1000, ".2f") + "M")

st.dataframe(latestData)

st.dataframe(df)
