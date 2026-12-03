import requests
import pandas as pd

# BLS series IDs for the 5 labor market indicators

series = {
    "Unemployment Rate": "LNS14000000",
    "Total Nonfarm Employment": "CES0000000001",
    "Labor Force Participation Rate": "LNS11300000",
    "Average Hourly Earnings": "CES0500000003",
    "Employment Population Ratio": "LNS12300000"
}

url = "https://api.bls.gov/publicAPI/v2/timeseries/data/"

allData = {}

for name in series:
    response = requests.get(url + series[name])
    data = response.json()
    allData[name] = data


