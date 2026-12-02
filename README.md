# ✈️ Airline Operations & Flight Delay Analysis (2019–2023)

**Python | Pandas | Plotly | Streamlit | GitHub**

## 📌 Project Overview

This project analyzes airline operations and flight delays using flight data from 2019 to 2023.

The goal is to understand how flight delay performance varies across airlines, airports, and months, identify the major recorded causes of delays, and examine cancellation patterns.

The project uses Python for data cleaning, analysis, and visualization, with an interactive Streamlit dashboard to present the findings.

**Dataset:** [Flight Delay and Cancellation Dataset (2019–2023) – Kaggle](https://www.kaggle.com/datasets/patrickzel/flight-delay-and-cancellation-dataset-2019-2023)

**Dataset Size:** 3,000,000 flight records

**Analysis Period:** January 2019 – August 2023

## 🎯 Business Questions

1. How does flight delay performance vary across airlines, airports, and months?
2. What are the major recorded causes of flight delays and how do they affect airline operations?

## 📊 Dashboard Pages

The interactive dashboard contains the following sections:

| Page | Description |
|---|---|
| Dashboard | Overall overview of flight operations and performance |
| Airline Performance | Compares departure and arrival delays across airlines |
| Airport Analysis | Identifies airports with higher average departure delays |
| Delay & Cancellation | Examines recorded delay causes and airline cancellation rates |
| Time Analysis | Explores monthly and yearly flight delay patterns |
| Data Explorer | Allows users to explore the underlying analysis datasets |

**Live Dashboard:** https://airline-operations-flight-delay-analysis-f8pfwrva2cawfjaefwqeb.streamlit.app/

## 🚀 Run the Project Locally

Follow these steps to run the project on your computer.

**1. Clone the repository**

```bash
git clone https://github.com/ZaimaHanna/Airline-Operations-Flight-Delay-Analysis
```

**2. Navigate to the project folder**

```bash
cd airline-operations-flight-delay-analysis
```

**3. Install the required libraries**

```bash
pip install -r requirements.txt
```

**4. Run the Streamlit application**

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## ☁️ Deploy on Streamlit Community Cloud

1. Push the project files to a GitHub repository.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect your GitHub account.
4. Select the project repository.
5. Choose the `main` branch.
6. Set the main file path to `app.py`.
7. Deploy the application.

## 📁 Project Structure

```text
airline-operations-flight-delay-analysis/
│
├── app.py
├── requirements.txt
├── Airline_Operations_Flight_Delay_Analysis.ipynb
│
├── data/
│   ├── airline_analysis.csv
│   ├── monthly_analysis.csv
│   ├── airport_analysis.csv
│   ├── delay_causes.csv
│   ├── cancellation_analysis.csv
│   ├── year_month_analysis.csv
│   ├── flight_status.csv
│   ├── scatter_sample.csv
│   └── boxplot_sample.csv
│
└── README.md
```

## 🧹 Data Cleaning & Preparation

The original dataset contains approximately 3 million flight records.

Data preparation and analysis were performed using Python in Google Colab.

The workflow includes:

- Inspecting the dataset structure and data types.
- Checking missing values and duplicate records.
- Examining unusual values and potential outliers in delay-related columns.
- Checking negative flight distances and delay values.
- Preparing analysis datasets for airlines, airports, months, cancellations, and delay causes.
- Exporting processed analysis results into CSV files for dashboard development.

**Note:** Negative departure and arrival delays can represent flights arriving or departing earlier than scheduled. They should not automatically be treated as invalid records.

The scatter plot and boxplot use sampled records for visualization, while the main aggregated analysis is based on the full dataset.

## 💡 Key Analysis Areas

The project explores:

- Average departure and arrival delays across airlines.
- Monthly changes in flight delay performance.
- Airports with higher average departure delays.
- Total recorded delay minutes by cause.
- Airline cancellation rates.
- Yearly and monthly delay patterns.
- Relationships between departure and arrival delays.
- Distribution of arrival delays across airlines.

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data analysis and processing |
| Pandas | Data manipulation and preparation |
| NumPy | Numerical operations |
| Matplotlib / Seaborn | Exploratory data visualization |
| Plotly | Interactive charts |
| Streamlit | Dashboard development |
| Google Colab | Python development environment |
| GitHub | Version control and project hosting |
| Kaggle | Dataset source |

## 📌 Project Outcome

This project demonstrates an end-to-end data analytics workflow, from working with a large dataset and preparing analysis outputs to building and deploying an interactive dashboard.

It provides an overview of airline operational performance, delay patterns, and cancellation trends through data-driven visualizations.
