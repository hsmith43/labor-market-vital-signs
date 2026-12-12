import streamlit as st
import pandas as pd
import plotly.express as px

# Formatting month-to-month changes for the dashboard
def formatChange(change, numberFormat, unit):
    if pd.isna(change):
        return "Data unavailable"
    elif change == 0:
        return "No change"
    else:
        return format(change, numberFormat) + unit

# Determining the appropriate color for changes
def changeColor(change, normalColor):
    if pd.isna(change):
        return "off"
    elif change == 0:
        return "off"
    else: 
        return normalColor

# Determining whether a change arrow should be displayed
def changeArrow(change):
    if pd.isna(change):
        return "off"
    elif change == 0:
        return "off"
    else:
        return "auto"

# Formatting metric values when data may be unavailable
def formatValue(value, numberFormat, prefix, suffix):
    if pd.isna(value):
        return "Data unavailable"
    else:
        return prefix + format(value, numberFormat) + suffix

# Creating a consistent visual style for the dashboard charts
def styleChart(chart):
    chart.update_layout(
        paper_bgcolor="#081710",
        plot_bgcolor="#102219",
        font=dict(
            family="Arial",
            color="#F4EADB",
            size=12
        ),
        title=dict(
            font=dict(
                family="Georgia",
                color="#C6AA70",
                size=22
            ),
            x=0.5,
            y=0.98,
            yanchor="top",
            pad=dict(b=15)
        ),
        margin=dict(l=80, r=35, t=85, b=60)
    )

    chart.update_xaxes(
        showgrid=False,
        showline=True,
        linecolor="#766644",
        automargin=True,
        title_standoff=15,
        title_font=dict(
            family="Georgia",
            size=16,
            color="#C6AA70"
        )
    )

    chart.update_yaxes(
        showgrid=True,
        gridcolor="#34483B",
        zeroline=False,
        automargin=True,
        title_standoff=15,
        title_font=dict(
            family="Georgia",
            size=16,
            color="#C6AA70"
        )
    )

# Configuring the dashboard layout
st.set_page_config(
    page_title="The Labor Market's Vital Signs",
    layout="wide"
)

# Creating a more professional dashboard heading
st.html("""
    <div style="text-align: center; padding: 10px 0 20px;">

        <p style="color: #C6AA70; font-size: 18px;">
            ───────────── ◆ ─────────────
        </p>

        <p style="color: #C6AA70; font-size: 13px; letter-spacing: 4px;">
            AN ECONOMIC RESEARCH DASHBOARD
        </p>

        <h1 style="color: #C6AA70; font-family: Georgia, serif; font-size: 44px; line-height: 1.2;">
            The Labor Market's
            <br>
            Vital Signs
        </h1>

        <p style="color: #F4EADB; font-family: Georgia, serif; font-style: italic; font-size: 20px;">
            The job market: thriving, surviving, or just vibing?
        </p>

        <p style="color: #B8B8A6; font-size: 15px;">
            An interactive health check of the U.S. labor market using Bureau of Labor Statistics data.
        </p>

        <p style="color: #C6AA70; font-size: 18px;">
            ────────── ◆ ──────────
        </p>

        <p style="color: #B8B8A6; font-size: 12px; letter-spacing: 2px;">
            EST. 2026 &nbsp; <span style="color: #C6AA70;">◆</span> &nbsp; DATA SINCE JAN. 2019
        </p>

    </div>
""")

# Loading the historical market data
df = pd.read_csv("labor_market_data.csv")

# Converting the Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Loading the historical industry earnings data
industryData = pd.read_csv("industry_earnings_data.csv")

# Converting the industry earnings Date column to datetime
industryData["Date"] = pd.to_datetime(industryData["Date"])

# Clarifying the private-sector benchmark label
industryData["Indicator"] = industryData["Indicator"].replace(
    "Total Private", "Total Private Sector"
)

# Loading the historical inflation data
inflationData = pd.read_csv("inflation_data.csv")

# Converting the inflation date column to datetime
inflationData["Date"] = pd.to_datetime(inflationData["Date"])

# Identifying the most recent reporting month
latestDate = df["Date"].max()

# Filtering the data to the most recent reporting month
latestData = df[df["Date"] == latestDate]

# Identifying the previous reporting month
previousDate = df[df["Date"] < latestDate]["Date"].max()

# Filtering the data to the previous reporting month
previousData = df[df["Date"] == previousDate]

# Customizing the metric card backgrounds and caption colors
st.html("""
    <style>
        [data-testid="stMetric"] {
            background-color: #15271E;
        }
        [data-testid="stCaptionContainer"] {
            opacity: 1;
        }
        [data-testid="stCaptionContainer"] p {
            color: #B8B8A6;
        }
    </style>
""")

# Displaying the most recent reporting month
st.subheader("The Monthly Pulse")
st.write("A snapshot of the latest labor market indicators and how they have changed since the previous reporting month.")
st.write(latestDate.strftime("%B %Y"))

# Creating five columns for the labor market indicators
col1, col2, col3, col4, col5 = st.columns(5)

# Retrieving the latest unemployment rate
unemployment = latestData[latestData["Indicator"] == "Unemployment Rate"]

# Retrieving the previous unemployment rate
previousUnemployment = previousData[previousData["Indicator"] == "Unemployment Rate"]

# Calculating the month-to-month change
unemploymentChange = unemployment["Value"].iloc[0] - previousUnemployment["Value"].iloc[0]

col1.metric(
    "Unemployment Rate",
    formatValue(unemployment["Value"].iloc[0], ".1f", "", "%"),
    delta=formatChange(unemploymentChange, ".1f", " pp"),
    delta_color=changeColor(unemploymentChange, "inverse"),
    delta_arrow=changeArrow(unemploymentChange),
    border=True,
    help="The percentage of people in the labor force who are not working but are actively looking for work or waiting to return from a temporary layoff."
)

# Retrieving the latest labor force participation rate
participation = latestData[latestData["Indicator"] == "Labor Force Participation Rate"]

# Retrieving the previous labor force participation rate
previousParticipation = previousData[previousData["Indicator"] == "Labor Force Participation Rate"]

# Calculating the month-to-month change
participationChange = participation["Value"].iloc[0] - previousParticipation["Value"].iloc[0]

col2.metric(
    "Labor Force Participation Rate",
    formatValue(participation["Value"].iloc[0], ".1f", "", "%"),
    delta=formatChange(participationChange, ".1f", " pp"),
    delta_color=changeColor(participationChange, "normal"),
    delta_arrow=changeArrow(participationChange),
    border=True,
    help="The percentage of eligible people age 16 and older who are participating in the workforce by either working or looking for work."
)

# Retrieving the latest employment population ratio
employmentRatio = latestData[latestData["Indicator"] == "Employment Population Ratio"]

# Retrieving the previous employment population ratio
previousEmploymentRatio = previousData[previousData["Indicator"] == "Employment Population Ratio"]

# Calculating the month-to-month change
employmentRatioChange = employmentRatio["Value"].iloc[0] - previousEmploymentRatio["Value"].iloc[0]

col3.metric(
    "Employment Population Ratio",
    formatValue(employmentRatio["Value"].iloc[0], ".1f", "", "%"),
    delta=formatChange(employmentRatioChange, ".1f", " pp"),
    delta_color=changeColor(employmentRatioChange, "normal"),
    delta_arrow=changeArrow(employmentRatioChange),
    border=True,
    help="The percentage of eligible people age 16 or older who are currently employed."
)

# Retrieving the latest average hourly earnings
earnings = latestData[latestData["Indicator"] == "Average Hourly Earnings"]

# Retrieving the previous average hourly earnings
previousEarnings = previousData[previousData["Indicator"] == "Average Hourly Earnings"]

# Calculating the month-to-month change
earningsChange = earnings["Value"].iloc[0] - previousEarnings["Value"].iloc[0]

col4.metric(
    "Average Hourly Earnings",
    formatValue(earnings["Value"].iloc[0], ".2f", "$", ""),
    delta=formatChange(earningsChange, ".2f", " USD"),
    delta_color=changeColor(earningsChange, "normal"),
    delta_arrow=changeArrow(earningsChange),
    border=True,
    help="The average amount earned per hour by employees in the private sector, before taxes and deductions."
)

# Retrieving the latest total nonfarm employment
employment = latestData[latestData["Indicator"] == "Total Nonfarm Employment"]

# Retrieving the previous total nonfarm employment
previousEmployment = previousData[previousData["Indicator"] == "Total Nonfarm Employment"]

# Calculating the month-to-month change in jobs
employmentChange = (employment["Value"].iloc[0] - previousEmployment["Value"].iloc[0]) * 1000

col5.metric(
    "Total Nonfarm Employment",
    formatValue(employment["Value"].iloc[0] / 1000, ".2f", "", "M"),
    delta=formatChange(employmentChange, ",.0f", " jobs"),
    delta_color=changeColor(employmentChange,"normal"),
    delta_arrow=changeArrow(employmentChange),
    border=True,
    help="The total number of payroll jobs across most U.S. industries, excluding farm workers and certain other groups."
)

# Explaining the month-to-month indicator changes
st.caption("Changes reflect the difference from the previous reporting month. pp = percentage points.")

# Explaining preliminary data and potential revisions
st.caption("Preliminary figures are subject to revision by the Bureau of Labor Statistics.")

st.divider()

# Introducing the historical trends section
st.subheader("The Historical Record")
st.write("Explore how the five key labor market indicators have changed over time.")

# Providing instructions for interacting with the historical charts
st.html("""
    <div style="border-left: 2px solid #C6AA70; padding-left: 16px;">
        <p style="color: #C6AA70; font-weight: bold;">
            A Note to the Curious Reader
        </p>
        <p style="color: #F4EADB; font-style: italic;">
            The historical record is yours to explore. Hover over individual data points for a closer look, or hover over any chart to reveal its toolbar in the upper-right corner. Here, you can zoom, pan, reset your view, and download the chart.
        </p>
    </div>
""")  
# Explaining the missing historical observations gap
st.caption("October 2025 household survey data is unavailable due to the federal government shutdown. Missing observations are intentionally displayed as gaps.")

# Creating columns for the historical visualizations
chartCol1, chartCol2 = st.columns(2)

# Preparing historical unemployment data for visualization
unemploymentHistory = df[df["Indicator"] == "Unemployment Rate"]

# Creating the historical unemployment rate chart
unemploymentChart = px.line(
    unemploymentHistory,
    x="Date",
    y="Value",
    title="Unemployment Rate Over Time",
    labels={"Value": "Unemployment Rate (%)"},
    markers=True
)

# Preserving gaps where historical data is unavailable (ex. 2025 Gov't shutdown)
unemploymentChart.update_traces(
    connectgaps=False,
    line_color="#C6AA70",
    line_width=3
)

# Applying the shared chart styling
styleChart(unemploymentChart)

# Highlighting the most recent available unemployment observation
latestUnemployment = unemploymentHistory.dropna(subset=["Value"]).iloc[-1]

unemploymentChart.add_annotation(
    x=latestUnemployment["Date"],
    y=latestUnemployment["Value"],
    text=format(latestUnemployment["Value"], ".1f") + "%",
    showarrow=False,
    yshift=25,
    font=dict(
        family="Georgia",
        size=16,
        color="#C6AA70"
    ),
    bgcolor="#1B3026",
    bordercolor="#C6AA70",
    borderpad=6
)

# Adding a guiding question to the unemployment chart for those who don't have an economics background
unemploymentChart.update_layout(
    title_subtitle=dict(
        text="What does unemployment tell us about the health of the labor market?",
        font=dict(
            family="Georgia",
            size=14,
            color="#F4EADB"
        )
    )
)

with chartCol1.container(border=True):
    st.html("""
        <p style="text-align: center; color: #C6AA70;
                  font-size: 11px; letter-spacing: 2px;
                  margin: 0;">
            FIGURE 01 &nbsp; ◆ &nbsp; UNEMPLOYMENT
        </p>
    """)
    st.plotly_chart(unemploymentChart, theme=None)

    # Helping readers interpret the unemployment rate
    st.html("""
        <div style="border-left: 2px solid #C6AA70;
                    padding: 8px 15px;">
            <p style="color: #C6AA70; font-family: Georgia, serif;
                      font-size: 16px; margin: 0 0 8px;">
                <strong>◆ Between the Lines</strong>
            </p>
            <p style="color: #F4EADB; font-size: 14px;
                      margin: 0; line-height: 1.6;">
                A declining unemployment rate can suggest improving labor
                market conditions, but it doesn't necessarily mean more
                people are finding jobs. Unemployment can also decline
                when people stop looking for work. Consider this indicator
                alongside the labor force participation rate.
            </p>
        </div>
    """)

# Preparing historical labor force participation data for visualization
participationHistory = df[df["Indicator"] == "Labor Force Participation Rate"]

#Creating the historical labor force participation chart
participationChart = px.line(
    participationHistory,
    x="Date",
    y="Value",
    title="Labor Force Participation Rate Over Time",
    labels={"Value": "Labor Force Participation Rate (%)"},
    markers=True
)

participationChart.update_traces(
    connectgaps=False,
    line_color="#91B39A",
    line_width=3
)

# Applying the shared chart style
styleChart(participationChart)

# Highlighting the most recent available participation observation
latestParticipation = participationHistory.dropna(subset=["Value"]).iloc[-1]

participationChart.add_annotation(
    x=latestParticipation["Date"],
    y=latestParticipation["Value"],
    text=format(latestParticipation["Value"], ".1f") + "%",
    showarrow=False,
    yshift=25,
    font=dict(
        family="Georgia",
        size=16,
        color="#C6AA70",
    ),
    bgcolor="#1B3026",
    bordercolor="#C6AA70",
    borderpad=6
)

# Adding a guiding question to the participation chart
participationChart.update_layout(
    title_subtitle=dict(
        text="How many people are working or actively looking for work?",
        font=dict(
            family="Georgia",
            size=14,
            color="#F4EADB"
        )
    )
)

with chartCol2.container(border=True):
    st.html("""
        <p style="text-align: center; color: #C6AA70;
                  font-size: 11px; letter-spacing: 2px;
                  margin: 0;">
            FIGURE 02 &nbsp; ◆ &nbsp; LABOR FORCE PARTICIPATION
        </p>
    """)
    st.plotly_chart(participationChart, theme=None)

    # Helping readers interpret the labor force participation rate
    st.html("""
        <div style="border-left: 2px solid #C6AA70;
                    padding: 8px 15px;">
            <p style="color: #C6AA70; font-family: Georgia, serif;
                      font-size: 16px; margin: 0 0 8px;">
                <strong>◆ Between the Lines</strong>
            </p>
            <p style="color: #F4EADB; font-size: 14px;
                      margin: 0; line-height: 1.6;">
                Labor force participation reflects the share of the
                eligible population that is working or actively seeking
                employment. A declining rate may reflect retirement,
                caregiving responsibilities, or discouraged workers.
                Lower unemployment does not always mean higher participation.
            </p>
        </div>
    """)

# Preparing historical employment population ratio data for visualization
employmentRatioHistory = df[df["Indicator"] == "Employment Population Ratio"]

#Creating the historical employment population ratio chart
employmentRatioChart = px.line(
    employmentRatioHistory,
    x="Date",
    y="Value",
    title="Employment Population Ratio Over Time",
    labels={"Value": "Employment Population Ratio (%)"},
    markers=True
)

employmentRatioChart.update_traces(
    connectgaps=False,
    line_color="#B8A0C9",
    line_width=3
)

# Applying the shared chart styling
styleChart(employmentRatioChart)

# Highlighting the most recent available employment ratio observation
latestEmploymentRatio = employmentRatioHistory.dropna(subset=["Value"]).iloc[-1]

employmentRatioChart.add_annotation(
    x=latestEmploymentRatio["Date"],
    y=latestEmploymentRatio["Value"],
    text=format(latestEmploymentRatio["Value"], ".1f") + "%",
    showarrow=False,
    yshift=25,
    font=dict(
        family="Georgia",
        size=16,
        color="#C6AA70"
    ),
    bgcolor="#1B3026",
    bordercolor="#C6AA70",
    borderpad=6
)

# Adding a guiding question to the employment population ratio chart
employmentRatioChart.update_layout(
    title_subtitle=dict(
        text="What share of the population is actually employed?",
        font=dict(
            family="Georgia",
            size=14,
            color="#F4EADB"
        )
    )
)

with chartCol1.container(border=True):
    st.html("""
        <p style="text-align: center; color: #C6AA70;
                  font-size: 11px; letter-spacing: 2px;
                  margin: 0;">
            FIGURE 03 &nbsp; ◆ &nbsp; EMPLOYMENT POPULATION RATIO
        </p>
    """)
    st.plotly_chart(employmentRatioChart, theme=None)

    # Helping readers interpret the employment population ratio
    st.html("""
        <div style="border-left: 2px solid #C6AA70;
                    padding: 8px 15px;">
            <p style="color: #C6AA70; font-family: Georgia, serif;
                      font-size: 16px; margin: 0 0 8px;">
                <strong>◆ Between the Lines</strong>
            </p>
            <p style="color: #F4EADB; font-size: 14px;
                      margin: 0; line-height: 1.6;">
                Unlike the unemployment rate, this indicator includes
                people outside the labor force in its denominator.
                It helps reveal how broadly employment is distributed
                across the eligible population. The sharp decline in
                2020 illustrates the pandemic's disruption to employment.
            </p>
        </div>
    """)

# Preparing historical average hourly earnings data for visualization
earningsHistory = df[df["Indicator"] == "Average Hourly Earnings"]

# Creating the historical average hourly earnings chart
earningsChart = px.line(
    earningsHistory,
    x="Date",
    y="Value",
    title="Average Hourly Earnings Over Time",
    labels={"Value": "Average Hourly Earnings ($)"},
    markers=True
)

earningsChart.update_traces(
    connectgaps=False,
    line_color="#D3A078",
    line_width=3
)


# Applying the shared chart styling
styleChart(earningsChart)

# Highlighting the most recent available earnings observation
latestEarnings = earningsHistory.dropna(subset=["Value"]).iloc[-1]

earningsChart.add_annotation(
    x=latestEarnings["Date"],
    y=latestEarnings["Value"],
    text="$" + format(latestEarnings["Value"], ".2f"),
    showarrow=False,
    yshift=25,
    font=dict(
        family="Georgia",
        size=16,
        color="#C6AA70"
    ),
    bgcolor="#1B3026",
    bordercolor="#C6AA70",
    borderpad=6
)

# Adding a guiding question to the earnings chart
earningsChart.update_layout(
    title_subtitle=dict(
        text="How have workers' average hourly earnings changed over time?",
        font=dict(
            family="Georgia",
            size=14,
            color="#F4EADB"
        )
    )
)

with st.container(border=True):
    st.html("""
        <p style="text-align: center; color: #C6AA70;
                  font-size: 11px; letter-spacing: 2px;
                  margin: 0;">
            FIGURE 05 &nbsp; ◆ &nbsp; AVERAGE HOURLY EARNINGS
        </p>
    """)
    st.plotly_chart(earningsChart, theme=None)

    # Helping readers interpret average hourly earnings
    st.html("""
        <div style="border-left: 2px solid #C6AA70;
                    padding: 8px 15px;">
            <p style="color: #C6AA70; font-family: Georgia, serif;
                      font-size: 16px; margin: 0 0 8px;">
                <strong>◆ Between the Lines</strong>
            </p>
            <p style="color: #F4EADB; font-size: 14px;
                      margin: 0; line-height: 1.6;">
                Rising average hourly earnings do not necessarily mean
                every worker is receiving a raise. The spike in 2020
                partly reflects changes in workforce composition as
                many lower-paid workers lost their jobs. Earnings
                growth should also be considered alongside inflation
                to better understand purchasing power.
            </p>
        </div>
    """)

# Preparing historical total nonfarm employment data for visualization
employmentHistory = df[df["Indicator"] == "Total Nonfarm Employment"].copy()

# Converting employment from thousands to millions
employmentHistory["Value"] = employmentHistory["Value"] / 1000

# Creating the historical total nonfarm employment chart
employmentChart = px.line(
    employmentHistory,
    x="Date",
    y="Value",
    title="Total Nonfarm Employment Over Time",
    labels={"Value": "Total Nonfarm Employment (Millions)"},
    markers=True
)

employmentChart.update_traces(
    connectgaps=False,
    line_color="#CE8D96",
    line_width=3
)


# Applying the shared chart styling
styleChart(employmentChart)

# Highlighting the most recent available employment observation
latestEmployment = employmentHistory.dropna(subset=["Value"]).iloc[-1]

employmentChart.add_annotation(
    x=latestEmployment["Date"],
    y=latestEmployment["Value"],
    text=format(latestEmployment["Value"], ".2f") + "M",
    showarrow=False,
    yshift=25,
    font=dict(
        family="Georgia",
        size=16,
        color="#C6AA70"
    ),
    bgcolor="#1B3026",
    bordercolor="#C6AA70",
    borderpad=6
)

# Adding a guiding question to the employment chart
employmentChart.update_layout(
    title_subtitle=dict(
        text="How has the number of payroll jobs changed over time?",
        font=dict(
            family="Georgia",
            size=14,
            color="#F4EADB"
        )
    )
)

with chartCol2.container(border=True):
    st.html("""
        <p style="text-align: center; color: #C6AA70;
                  font-size: 11px; letter-spacing: 2px;
                  margin: 0;">
            FIGURE 04 &nbsp; ◆ &nbsp; NONFARM EMPLOYMENT
        </p>
    """)
    st.plotly_chart(employmentChart, theme=None)

    # Helping readers interpret total nonfarm employment
    st.html("""
        <div style="border-left: 2px solid #C6AA70;
                    padding: 8px 15px;">
            <p style="color: #C6AA70; font-family: Georgia, serif;
                      font-size: 16px; margin: 0 0 8px;">
                <strong>◆ Between the Lines</strong>
            </p>
            <p style="color: #F4EADB; font-size: 14px;
                      margin: 0; line-height: 1.6;">
                Nonfarm employment measures payroll jobs rather than
                individual workers. The sharp decline in 2020
                illustrates the scale of pandemic-related job losses,
                while the subsequent recovery shows how employment
                levels have rebuilt over time.
            </p>
        </div>
    """)


st.divider()

# Introducing the industry earnings comparison
st.subheader("Not All Paychecks Are Created Equal")
st.write("Explore how average hourly earnings differ across selected industries and compare them with the overall private-sector average.")
st.write("While the national private-sector average provides a broad overview of earnings, it does not necessarily reflect the experience of workers in individual industries.")

# Explaining how to interact with the chart legend
st.caption("Customize your comparison by clicking an industry in the legend to hide or restore its data. Double-click an industry to isolate it, and double-click again to restore all industries.")

# Creating the historical industry earnings comparison chart
industryChart = px.line(
    industryData,
    x="Date",
    y="Value",
    color="Indicator",
    color_discrete_map={
        "Total Private Sector": "#C6AA70",
        "Financial Activities": "#B8A0C9",
        "Professional and Business Services": "#91B39A",
        "Manufacturing": "#D3A078",
        "Retail Trade": "#8EACCA",
        "Leisure and Hospitality": "#CE8D96",
        "Food Services and Drinking Places": "#E0D6BA"
    },
    title="Average Hourly Earnings by Industry",
    labels={
        "Value": "Average Hourly Earnings ($)",
        "Indicator": "Industry"
    },
    markers=True
)

# Emphasizing the overall private-sector earnings benchmark
industryChart.update_traces(
    line_dash="dash",
    line_width=4,
    selector={"name": "Total Private Sector"}
)


# Applying the shared chart styling
styleChart(industryChart)

# Adding a guiding question to the industry earnings chart
industryChart.update_layout(
    title_subtitle=dict(
        text="Does the national earnings average tell the whole story?",
        font=dict(
            family="Georgia",
            size=14,
            color="#F4EADB"
        )
    )
)

# Displaying the industry earnings chart
with st.container(border=True):
    st.html("""
        <p style="text-align: center; color: #C6AA70;
                  font-size: 11px; letter-spacing: 2px;
                  margin: 0;">
            FIGURE 06 &nbsp; ◆ &nbsp; INDUSTRY EARNINGS
        </p>
    """)
    st.plotly_chart(industryChart, theme=None)

    # Helping readers interpret differences in industry earnings
    st.html("""
        <div style="border-left: 2px solid #C6AA70;
                    padding: 8px 15px;">
            <p style="color: #C6AA70; font-family: Georgia, serif;
                      font-size: 16px; margin: 0 0 8px;">
                <strong>◆ Between the Lines</strong>
            </p>
            <p style="color: #F4EADB; font-size: 14px;
                      margin: 0; line-height: 1.6;">
                The national private-sector average doesn't tell the
                whole story. Workers in different industries may
                experience economic growth very differently.
                Comparing earnings across industries helps us see
                how much those experiences can differ, even when
                the national average is increasing.
            </p>
        </div>
    """)


# Explaining considerations when comparing industry earnings
st.caption("Reporting dates may vary by industry. Hover over individual data points to view the corresponding reporting month.")
st.caption("Industry categories may overlap. Food Services and Drinking Places is part of Leisure and Hospitality.")
st.caption("Average hourly earnings represent industry-level averages, not individual wages, and are not adjusted for inflation.")

st.divider()

# Introducing the earnings and inflation comparison
st.subheader("The Price of Progress")
st.write("Explore whether growth in average hourly earnings has kept pace with rising consumer prices.")
st.write("An increase in earnings does not necessarily mean an increase in purchasing power if the cost of goods and services is also rising.")

# Preparing average hourly earnings for the inflation comparison
comparisonEarnings = df[df["Indicator"] == "Average Hourly Earnings"].copy()
comparisonInflation = inflationData.copy()

# Identifying the latest shared reporting month
earningsEndDate = comparisonEarnings["Date"].max()
inflationEndDate = comparisonInflation["Date"].max()

if earningsEndDate < inflationEndDate:
    comparisonEndDate = earningsEndDate
else:
    comparisonEndDate = inflationEndDate

# Restricting both datasets to the same reporting period
comparisonEarnings = comparisonEarnings[comparisonEarnings["Date"] <= comparisonEndDate]
comparisonInflation = comparisonInflation[comparisonInflation["Date"] <= comparisonEndDate]

# Identifying the January 2019 baseline values
earningsBaseline = comparisonEarnings[comparisonEarnings["Date"] == "2019-01-01"]["Value"].iloc[0]
inflationBaseline = comparisonInflation[comparisonInflation["Date"] == "2019-01-01"]["Value"].iloc[0]

# Rebasing earnings and consumer prices to a common starting value of 100
comparisonEarnings["Indexed Value"] = (comparisonEarnings["Value"] / earningsBaseline) * 100
comparisonInflation["Indexed Value"] = (comparisonInflation["Value"] / inflationBaseline) * 100

# Clarifying the indicator labels for the comparison chart
comparisonEarnings["Indicator"] = "Hourly Earnings"
comparisonInflation["Indicator"] = "Consumer Prices"

# Combining the indexed earnings and inflation data
comparisonData = pd.concat(
    [comparisonEarnings, comparisonInflation],
    axis=0
).reset_index(drop=True)

# Creating the historical earnings and inflation comparison chart
comparisonChart = px.line(
    comparisonData,
    x="Date",
    y="Indexed Value",
    color="Indicator",
    color_discrete_map={
        "Hourly Earnings": "#D3A078",
        "Consumer Prices": "#8EACCA"
    },
    title="Hourly Earnings vs. Consumer Prices",
    labels={
        "Indexed Value": "Index (January 2019 = 100)",
        "Indicator": "Indicator"
    },
    markers=True
)

# Preserving gaps where historical data is unavailable
comparisonChart.update_traces(
    connectgaps=False,
    line_width=3
)


# Applying the shared chart styling
styleChart(comparisonChart)

# Adding a guiding question to the earnings and inflation comparison
comparisonChart.update_layout(
    title_subtitle=dict(
        text="Are workers earning more, or can they actually afford more?",
        font=dict(
            family="Georgia",
            size=14,
            color="#F4EADB"
        )
    )
)

# Displaying the earnings and inflation comparison chart
with st.container(border=True):
    st.html("""
        <p style="text-align: center; color: #C6AA70;
                  font-size: 11px; letter-spacing: 2px;
                  margin: 0;">
            FIGURE 07 &nbsp; ◆ &nbsp; EARNINGS AND INFLATION
        </p>
    """)
    st.plotly_chart(comparisonChart, theme=None)

    # Helping readers interpret earnings growth alongside inflation
    st.html("""
        <div style="border-left: 2px solid #C6AA70;
                    padding: 8px 15px;">
            <p style="color: #C6AA70; font-family: Georgia, serif;
                      font-size: 16px; margin: 0 0 8px;">
                <strong>◆ Between the Lines</strong>
            </p>
            <p style="color: #F4EADB; font-size: 14px;
                      margin: 0; line-height: 1.6;">
                Higher earnings do not automatically translate into
                greater purchasing power. When earnings grow faster
                than consumer prices, average purchasing power may
                improve. However, individual experiences can vary
                depending on wage growth, spending habits, and the
                cost of essential goods and services.
            </p>
        </div>
    """)

# Explaining how to interpret the indexed comparison
st.caption("Both indicators are indexed to January 2019 = 100 to compare their relative growth over time.")

st.caption("The comparison ends at the earlier of the two latest reporting months to maintain a consistent reporting period.")

st.caption("This comparison illustrates relative growth in earnings and consumer prices, rather than directly calculating inflation-adjusted wages.")

st.divider()

# Providing access to the underlying labor market data
with st.expander("The Archives - Explore the Raw Data"):
    st.dataframe(df)
    
# Introducing The Footnotes
st.divider()

st.html("""
    <div style="text-align: center; padding: 5px 0;">
        <h2 style="color: #C6AA70; font-family: Georgia, serif; font-size: 34px;">
            The Footnotes
        </h2>
        <p style="color: #B8B8A6; font-family: Georgia, serif; font-style: italic; font-size: 17px;">
            A few considerations for the discerning reader.
        </p>
        <p style="color: #C6AA70; margin: 0;">
            ───────────── ◆ ─────────────
        </p>
    </div>
""")

# Organizing the footnotes into two columns
footnoteCol1, footnoteCol2 = st.columns(2)

# Explaining the data sources and collection process
with footnoteCol1:
    st.html("""
        <div style="padding: 0 20px; max-width: 650px; margin-left: auto;">
            <h3 style="color: #C6AA70; font-family: Georgia, serif;">
                I. Sources &amp; Methodology
            </h3>

            <p style="color: #C6AA70; font-size: 12px; letter-spacing: 2px;">
                01 — DATA PROVENANCE
            </p>
            <p style="color: #F4EADB;">
                All economic data is sourced from the U.S. Bureau of Labor Statistics.
            </p>

            <p style="color: #C6AA70; font-size: 12px; letter-spacing: 2px;">
                02 — DATA COLLECTION
            </p>
            <p style="color: #F4EADB;">
                Data is collected through the BLS Public Data API. The collection process is designed to run monthly.
            </p>

            <p style="color: #C6AA70; font-size: 12px; letter-spacing: 2px;">
                03 — MISSING OBSERVATIONS
            </p>
            <p style="color: #F4EADB;">
                Unavailable observations are preserved as gaps rather than replaced with estimated values.
            </p>
        </div>
    """)

# Explaining important considerations when interpreting the data
with footnoteCol2:
    st.html("""
        <div style="border-left: 1px solid #C6AA70; padding: 0 20px; max-width: 650px;">
            <h3 style="color: #C6AA70; font-family: Georgia, serif;">
                II. Interpretive Notes
            </h3>

            <p style="color: #C6AA70; font-size: 12px; letter-spacing: 2px;">
                04 — SEASONAL ADJUSTMENTS
            </p>
            <p style="color: #F4EADB;">
                The reported indicators are adjusted to account for recurring seasonal patterns.
            </p>

            <p style="color: #C6AA70; font-size: 12px; letter-spacing: 2px;">
                05 — DATA REVISIONS
            </p>
            <p style="color: #F4EADB;">
                Historical and preliminary figures are subject to revision by the Bureau of Labor Statistics.
            </p>

            <p style="color: #C6AA70; font-size: 12px; letter-spacing: 2px;">
                06 — NOMINAL EARNINGS
            </p>
            <p style="color: #F4EADB;">
                Average hourly earnings are reported in nominal dollars and are not adjusted for inflation.
            </p>
        </div>
    """)

# Providing resources for further exploration
st.html("""
    <div style="text-align: center; padding: 5px 0;">

        <p style="color: #C6AA70; margin: 0;">
            ────────── ◆ ──────────
        </p>

        <h3 style="color: #C6AA70; font-family: Georgia, serif;">
            For the Curious Reader
        </h3>

        <p style="color: #B8B8A6; font-style: italic;">
            Every good story deserves a little further reading.
        </p>

        <a href="https://www.bls.gov/" target="_blank" style="color: #C6AA70; text-decoration: underline;">
            Bureau of Labor Statistics
        </a>

        <span style="color: #C6AA70; padding: 0 12px;">◆</span>

        <a href="https://www.bls.gov/developers/" target="_blank" style="color: #C6AA70; text-decoration: underline;">
            BLS Public Data API
        </a>

        <span style="color: #C6AA70; padding: 0 12px;">◆</span>

        <a href="https://github.com/hsmith43/labor-market-vital-signs" target="_blank" style="color: #C6AA70; text-decoration: underline;">
            Project Repository
        </a>

    </div>
""")

# Closing the dashboard with an academic signature
st.html("""
    <div style="text-align: center; padding: 5px 0;">
        <p style="color: #B8B8A6; font-size: 13px; letter-spacing: 1px; margin: 0 0 8px;">
            Hayley Smith &nbsp; · &nbsp; Econ 8320 &nbsp; · &nbsp; Fall 2026
        </p>
        <p style="color: #C6AA70; font-size: 20px; margin: 0;">
            ◆
        </p>
    </div>
""")
