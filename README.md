# The Labor Market's Vital Signs

*The job market: thriving, surviving, or just vibing?*

## Project Overview

A low unemployment rate could suggest a strong economy, but what about people who have stopped looking for work? Are employers adding jobs? Are wages increasing? Are those wage increases keeping pace with the rising cost of living?

These questions deserve more than a single percentage and a vaguely reassuring headline.

The Labor Market's Vital Signs is an interactive economic research dashboard that examines the overall health of the U.S. labor market using data from the U.S. Bureau of Labor Statistics (BLS). Much like a routine health checkup, the dashboard examines several economic vital signs to provide a more complete picture of workforce conditions.

Drawing on my professional background in Learning and Development, I designed this dashboard to make economic information more accessible to individuals without an economics background. Rather than simply presenting numbers, the goal is to help readers understand what those numbers tell us, why they matter, and how they contribute to the broader economic story.

The project examines five core labor market indicators, explores differences in average hourly earnings across selected industries, and compares earnings growth with changes in consumer prices.

## Live Dashboard

[Explore The Labor Market's Vital Signs](https://labor-market-vital-signs-ppaudnx5cvolfthkeqfggp.streamlit.app/)

## Dashboard Features

### The Monthly Pulse

A snapshot of the five core labor market indicators, including their most recent reported values and month-to-month changes.

### The Historical Record

Interactive historical visualizations that allow readers to explore trends, examine individual observations, and compare changes over time.

### Not All Paychecks Are Created Equal

A comparison of average hourly earnings across selected industries against the overall private-sector average, highlighting differences that may be overlooked when examining aggregate earnings alone.

### The Price of Progress

An indexed comparison of average hourly earnings and consumer prices, exploring whether earnings growth has kept pace with rising prices.

### The Archives

Access to the underlying core labor market dataset for readers interested in exploring the data directly.

### The Footnotes

Additional information about data sources, methodology, seasonal adjustments, revisions, and important considerations when interpreting the dashboard.

## Data Sources & Indicators

All economic data used in this project is collected through the [Bureau of Labor Statistics Public API](https://www.bls.gov/developers/). Historical data begins in January 2019 and extends through the most recent available reporting periods.

The dashboard uses seasonally adjusted data to help distinguish broader economic trends from recurring seasonal patterns.

### Core Labor Market Indicators

| Indicator | BLS Series ID | Description |
| --- | --- | --- |
| Unemployment Rate | LNS14000000 | Percentage of the labor force that is unemployed. |
| Total Nonfarm Employment | CES0000000001 | Number of payroll jobs across nonfarm industries. |
| Labor Force Participation Rate | LNS11300000 | Percentage of the civilian noninstitutional population aged 16 and older that is employed or unemployed and in the labor force. |
| Average Hourly Earnings | CES0500000003 | Average hourly earnings of employees in the private sector. |
| Employment Population Ratio | LNS12300000 | Percentage of the civilian noninstitutional population aged 16 and older that is employed. |

### Industry Earnings Indicators

The industry earnings comparison examines average hourly earnings across selected industries using the overall private-sector average as a benchmark.

| Industry | BLS Series ID |
| --- | --- |
| Total Private Sector | CES0500000003 |
| Retail Trade | CES4200000003 |
| Leisure and Hospitality | CES7000000003 |
| Food Services and Drinking Places | CES7072200003 |
| Manufacturing | CES3000000003 |
| Financial Activities | CES5500000003 |
| Professional and Business Services | CES6000000003 |

### Inflation Indicator

| Indicator | BLS Series ID | Description |
| --- | --- | --- |
| Consumer Price Index (CPI-U) | CUSR0000SA0 | Measures changes over time in consumer prices for a basket of goods and services. |

In total, the project collects 12 unique BLS data series. Average hourly earnings for the total private sector is used in both the core labor market analysis and the industry earnings comparison.

## Repository Structure

The repository separates data collection, historical datasets, dashboard development, and automated updates to support maintainability and reproducibility.

| File | Purpose |
| --- | --- |
| `app.py` | Contains the Streamlit dashboard, visualizations, calculations, and interpretive content. |
| `collect_data.py` | Collects, processes, and validates the five core labor market indicators. |
| `collect_industry_data.py` | Collects, processes, and validates industry-level average hourly earnings. |
| `collect_inflation_data.py` | Collects, processes, and validates historical Consumer Price Index data. |
| `labor_market_data.csv` | Stores historical data for the five core labor market indicators. |
| `industry_earnings_data.csv` | Stores historical industry earnings data. |
| `inflation_data.csv` | Stores historical Consumer Price Index data. |
| `requirements.txt` | Identifies the Python libraries required to run the project. |
| `.streamlit/config.toml` | Defines the dashboard's visual theme and appearance. |
| `.github/workflows/update_data.yml` | Defines the automated data collection workflow using GitHub Actions. |
| `.gitignore` | Identifies files and directories excluded from version control. |
| `README.md` | Provides project documentation, methodology, and references. |

## Data Collection & Methodology

The project uses Python to collect, process, validate, and store economic data retrieved through the BLS Public API. Three separate data collection scripts allow the core labor market indicators, industry earnings, and consumer prices to be maintained independently.

### Data Collection

- Requests historical monthly data beginning in January 2019.
- Retrieves data using the BLS Public API and a registered API key.
- Checks API responses for errors before processing the returned data.

### Data Processing and Validation

- Converts the returned data into pandas DataFrames.
- Converts reported values into numeric data and constructs standardized dates.
- Identifies preliminary observations that may be subject to revision.
- Preserves unavailable observations as missing values rather than replacing them with estimated values.
- Checks for duplicate observations, missing series, and inconsistencies in reporting periods.
- Sorts and exports the processed data into CSV files.

### Dashboard Analysis

The dashboard reads the stored CSV files rather than requesting new data from the BLS API each time a user accesses the application.

Month-to-month changes are calculated by comparing the two most recent reporting months. Changes in percentage-based indicators are expressed in percentage points, while changes in earnings and employment are expressed in dollars and jobs, respectively.

For the earnings and inflation comparison, both series are indexed to a common starting value of 100 in January 2019. This allows their relative growth to be compared despite differences in their original units of measurement.

The indexed comparison uses the latest shared reporting period to ensure consistency between the two series.

## Automated Updates

The project uses GitHub Actions to automate the data collection process and maintain the historical datasets.

The workflow is designed to run monthly and can also be triggered manually when necessary.

During each execution, the workflow:

1. Checks out the repository.
2. Configures the Python environment.
3. Installs the required dependencies.
4. Executes all three data collection scripts.
5. Checks whether the historical datasets have changed.
6. Commits and pushes updated CSV files when changes are detected.

If no changes are detected, the workflow completes without creating an unnecessary commit.

The BLS API key is stored securely using GitHub Actions secrets rather than being included directly in the source code.

Separating data collection from dashboard execution reduces unnecessary API requests and allows users to explore the dashboard without triggering additional data collection.

## Running the Project Locally

The dashboard can be run locally using the historical datasets included in this repository.

### Requirements

- Python 3.12
- Required Python libraries listed in `requirements.txt`

### Installation

1. Clone or download this repository.
2. Open a terminal in the project directory.
3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Launch the Streamlit dashboard:

```bash
streamlit run app.py
```

A BLS API key is not required to view the dashboard using the existing CSV files.

To retrieve updated data independently, obtain a registered BLS API key and configure it as an environment variable named `BLS_API_KEY` before executing the data collection scripts.

## Limitations & Considerations

Although the dashboard provides a broad overview of labor market conditions, several considerations should be kept in mind when interpreting the data.

- **Historical Coverage:** The project uses historical data beginning in January 2019. Longer-term economic trends and previous economic cycles are outside the current scope of the dashboard.
- **Missing Observations:** Unavailable observations, including those associated with the October 2025 federal government shutdown, are preserved as missing values rather than estimated or interpolated.
- **Preliminary Data and Revisions:** Recently published figures may be preliminary and are subject to revision by the Bureau of Labor Statistics.
- **Reporting Periods:** Different economic indicators and industries may have different publication schedules. The core data collection script requires consistent reporting periods across its five indicators, which may temporarily delay updates when reporting periods differ.
- **Industry Averages:** Average hourly earnings represent aggregate earnings rather than individual wages. These averages do not capture differences in individual circumstances, occupations, or geographic locations.
- **Industry Overlap:** Some industry classifications overlap. For example, Food Services and Drinking Places is included within Leisure and Hospitality.
- **Nominal Earnings:** Average hourly earnings are reported in nominal dollars and do not independently account for changes in purchasing power.
- **Indexed Comparisons:** The comparison of earnings and consumer prices illustrates relative growth over time rather than directly calculating inflation-adjusted wages.
- **Economic Interpretation:** No single indicator provides a complete assessment of labor market health. The indicators should be considered collectively and within their broader economic context.

## Documentation & References

This project builds upon programming, data analysis, and visualization techniques introduced throughout Econ 8320: Tools for Data Analysis. Additional documentation was consulted to extend these techniques into a publicly deployed and maintainable application.

### Economic Data and Methodology

- [Bureau of Labor Statistics](https://www.bls.gov/)
- [BLS Public Data API](https://www.bls.gov/developers/)
- [BLS API Version 2.0 Documentation](https://www.bls.gov/developers/api_signature_v2.htm)
- [Current Employment Statistics](https://www.bls.gov/ces/)
- [Current Population Survey](https://www.bls.gov/cps/)
- [Consumer Price Index](https://www.bls.gov/cpi/)

### Python and Data Processing

- [Python Documentation](https://docs.python.org/3/)
- [Python Built-in Functions](https://docs.python.org/3/library/functions.html)
- [Python Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Python Operating System Interface](https://docs.python.org/3/library/os.html)
- [Python Date and Time Documentation](https://docs.python.org/3/library/datetime.html)
- [Requests Documentation](https://requests.readthedocs.io/en/latest/user/quickstart/)
- [pandas API Reference](https://pandas.pydata.org/docs/reference/index.html)
- [pandas Missing Data Documentation](https://pandas.pydata.org/docs/user_guide/missing_data.html)
- [pandas DataFrame Concatenation](https://pandas.pydata.org/docs/reference/api/pandas.concat.html)
- [pandas DataFrame Drop Missing Values](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.dropna.html)

### Dashboard Development

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Streamlit Metric Cards](https://docs.streamlit.io/develop/api-reference/data/st.metric)
- [Streamlit Layouts and Containers](https://docs.streamlit.io/develop/api-reference/layout)
- [Streamlit Configuration](https://docs.streamlit.io/develop/api-reference/configuration/config.toml)
- [Streamlit Theming](https://docs.streamlit.io/develop/concepts/configuration/theming)
- [Streamlit Community Discussion: Centering Text](https://discuss.streamlit.io/t/justifying-or-centering-text-on-streamlit/11564)
- [Plotly Python Documentation](https://plotly.com/python/)
- [Plotly Line Charts](https://plotly.com/python/line-charts/)
- [Plotly Discrete Colors](https://plotly.com/python/discrete-color/)
- [Plotly Creating and Updating Figures](https://plotly.com/python/creating-and-updating-figures/)
- [Plotly Legends](https://plotly.com/python/legend/)
- [Plotly Figure Reference](https://plotly.com/python/reference/)
- [Plotly Text and Annotations](https://plotly.com/python/text-and-annotations/)
- [Plotly Axes](https://plotly.com/python/axes/)
- [Streamlit Plotly Charts](https://docs.streamlit.io/develop/api-reference/charts/st.plotly_chart)
- [Streamlit HTML](https://docs.streamlit.io/develop/api-reference/text/st.html)

### Visual Design

- [MDN HTML Reference](https://developer.mozilla.org/en-US/docs/Web/HTML)
- [MDN CSS Reference](https://developer.mozilla.org/en-US/docs/Web/CSS)

### Automation and Version Control

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [GitHub Actions Scheduled Workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)
- [Crontab Guru](https://crontab.guru/)
- [GitHub Markdown Formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- [GitHub Markdown Tables](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-tables)

## About the Project

**Author:** Hayley Smith

**Course:** Econ 8320 - Tools for Data Analysis

**Project:** Fall 2026 Semester Project

This project combines economic analysis, programming, data visualization, and instructional design to create an accessible exploration of the U.S. labor market.

Inspired by my professional experience in Learning and Development, the project emphasizes not only what economic indicators measure, but also why they matter and how they can be interpreted.

The dashboard was developed as an application of the skills acquired throughout the course, while exploring additional tools and techniques to support interactive visualization, public deployment, and automated data collection.
