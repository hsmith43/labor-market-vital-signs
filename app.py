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

# Identifying the previous reporting month
previousDate = df[df["Date"] < latestDate]["Date"].max()

# Filtering the data to the previous reporting month
previousData = df[df["Date"] == previousDate]

# Displaying the most recent reporting month
st.subheader("Latest Labor Market Indicators")
st.write(latestDate.strftime("%B %Y"))

#Creating five columns for the labor market indicators
col1, col2, col3, col4, col5 = st.columns(5)

# Retrieving the latest unemployment rate
unemployment = latestData[latestData["Indicator"] == "Unemployment Rate"]

# Retrieving the previous unemployment rate
previousUnemployment = previousData[previousData["Indicator"] == "Unemployment Rate"]

# Calculating the month-to-month change
unemploymentChange = unemployment["Value"].iloc[0] - previousUnemployment["Value"].iloc[0]

col1.metric(
    "Unemployment Rate",
    str(unemployment["Value"].iloc[0]) + "%",
    delta=format(unemploymentChange, ".1f") + " pp",
    delta_color="inverse"
)

# Retrieving the latest labor force participation rate
participation = latestData[latestData["Indicator"] == "Labor Force Participation Rate"]

# Retrieving the previous labor force participation rate
previousParticipation = previousData[previousData["Indicator"] == "Labor Force Participation Rate"]

# Calculating the month-to-month change
participationChange = participation["Value"].iloc[0] - previousParticipation["Value"].iloc[0]

col2.metric(
    "Labor Force Participation Rate",
    str(participation["Value"].iloc[0]) + "%",
    delta=format(participationChange, ".1f") + " pp",
    delta_color="normal"
)

# Retrieving the latest employment population ratio
employmentRatio = latestData[latestData["Indicator"] == "Employment Population Ratio"]

# Retrieving the previous employment population ratio
previousEmploymentRatio = previousData[previousData["Indicator"] == "Employment Population Ratio"]

# Calculating the month-to-month change
employmentRatioChange = employmentRatio["Value"].iloc[0] - previousEmploymentRatio["Value"].iloc[0]

col3.metric(
    "Employment Population Ratio",
    str(employmentRatio["Value"].iloc[0]) + "%",
    delta=format(employmentRatioChange, ".1f") + " pp",
    delta_color="normal"
)

# Retrieving the latest average hourly earnings
earnings = latestData[latestData["Indicator"] == "Average Hourly Earnings"]

# Retrieving the previous average hourly earnings
previousEarnings = previousData[previousData["Indicator"] == "Average Hourly Earnings"]

# Calculating the month-to-month change
earningsChange = earnings["Value"].iloc[0] - previousEarnings["Value"].iloc[0]

col4.metric(
    "Average Hourly Earnings",
    "$" + format(earnings["Value"].iloc[0], ".2f"),
    delta=format(earningsChange, ".2f") + " USD",
    delta_color="normal"
)

# Retrieving the latest total nonfarm employment
employment = latestData[latestData["Indicator"] == "Total Nonfarm Employment"]

# Retrieving the previous total nonfarm employment
previousEmployment = previousData[previousData["Indicator"] == "Total Nonfarm Employment"]

# Calculating the month-to-month change in jobs
employmentChange = (employment["Value"].iloc[0] - previousEmployment["Value"].iloc[0]) * 1000

col5.metric(
    "Total Nonfarm Employment",
    format(employment["Value"].iloc[0] / 1000, ".2f") + "M",
    delta=format(employmentChange, ",.0f") + " jobs",
    delta_color="normal"
)

st.dataframe(latestData)

st.dataframe(df)
