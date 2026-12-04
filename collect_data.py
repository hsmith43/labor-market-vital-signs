import requests
import pandas as pd
import os
from datetime import datetime

# Retrieve the API key from the environment
apiKey = os.environ["BLS_API_KEY"]

# BLS series IDs for the 5 labor market indicators
series = {
    "Unemployment Rate": "LNS14000000",
    "Total Nonfarm Employment": "CES0000000001",
    "Labor Force Participation Rate": "LNS11300000",
    "Average Hourly Earnings": "CES0500000003",
    "Employment Population Ratio": "LNS12300000"
}

# Base URL for the BLS Public API
url = "https://api.bls.gov/publicAPI/v2/timeseries/data/"

# Request all five indicators together
parameters = {
    "seriesid": list(series.values()),
    "startyear": "2024",
    "endyear": str(datetime.now().year),
    "registrationkey": apiKey
}

response = requests.post(url, json=parameters, timeout=30)
response.raise_for_status()
data = response.json()

# Stop data collection if the API request fails
if data["status"] != "REQUEST_SUCCEEDED":
    raise ValueError(data["message"])

# Match the returned series IDs to their indicator names
allData = {}

for name in series:
    for result in data["Results"]["series"]:
        if result["seriesID"] == series[name]:
            allData[name] = result["data"]

# Verify that all requested indicators were returned
if len(allData) != len(series):
    raise ValueError("One or more indicators are missing")

# Verify that each indicator contains historical data
for name in allData:
    if len(allData[name]) == 0:
        raise ValueError(name + " contains no historical data")

# Extract the historical observations for each indicator
rows = []

for name in allData:
    records = allData[name]

    for record in records:

        # Check if the reported value is preliminary
        preliminary = False

        for note in record["footnotes"]:
            if "code" in note:
                if note["code"] == "P":
                    preliminary = True

        rows.append({
            "Indicator": name,
            "Year": record["year"],
            "Month": record["period"],
            "Value": record["value"],
            "Preliminary": preliminary
        })

df = pd.DataFrame(rows)

# Replace missing values before converting to numeric data
df["Value"] = df["Value"].replace("-", float("nan"))

# Converting values and years to numeric data
df["Value"] = pd.to_numeric(df["Value"])
df["Year"] = df["Year"].astype(int)

# Removing the M from each month and converting to integers
df["Month"] = df["Month"].str.replace("M", "").astype(int)

# Combining the month and year into a date
df["Date"] = pd.to_datetime(df[["Year", "Month"]].assign(Day=1))

# Checking for duplicate observations
if df.duplicated(subset=["Indicator", "Date"]).sum() > 0:
    raise ValueError("Duplicate observations found")

# Checking for missing monthly records due to gov't shutdown
for name in series:
    indicatorData = df[df["Indicator"] == name]

    firstDate = indicatorData["Date"].min()
    lastDate = indicatorData["Date"].max()

    expectedMonths = (lastDate.year - firstDate.year) * 12 
    expectedMonths = expectedMonths + lastDate.month - firstDate.month + 1

    if len(indicatorData) != expectedMonths:
        raise ValueError(name + " is missing monthly records")

# Checking that all indicators cover the same date range
for name in series:
    indicatorData = df[df["Indicator"] == name]

    if indicatorData["Date"].min() != df["Date"].min():
        raise ValueError(name + " has a different start date")

    if indicatorData["Date"].max() != df["Date"].max():
        raise ValueError(name + " has a different end date")

# Sorting the data by indicator and date
df = df.sort_values(["Indicator", "Date"])
df = df.reset_index(drop=True)

# Saving the historical data to a CSV file
df.to_csv("labor_market_data.csv", index=False)
