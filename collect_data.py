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
