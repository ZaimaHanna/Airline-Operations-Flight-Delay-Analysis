from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ------------------------------------------------------------
# Airline Operations & Flight Delay Analysis
# Streamlit dashboard built from the nine exported analysis CSVs
# ------------------------------------------------------------

st.set_page_config(
    page_title="Airline Operations Dashboard",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_DIR = Path(__file__).parent / "data"

FILES = {
    "airline": "airline_analysis.csv",
    "monthly": "monthly_analysis.csv",
    "airport": "airport_analysis.csv",
    "causes": "delay_causes.csv",
    "cancellation": "cancellation_analysis.csv",
    "year_month": "year_month_analysis.csv",
    "status": "flight_status.csv",
    "scatter": "scatter_sample.csv",
    "boxplot": "boxplot_sample.csv",
}

@st.cache_data
def load_data():
    data = {}
    missing = []
    for key, filename in FILES.items():
        path = DATA_DIR / filename
        if not path.exists():
            missing.append(str(path))
            continue
        data[key] = pd.read_csv(path)
    if missing:
        raise FileNotFoundError("Missing required data files: " + ", ".join(missing))
    return data

try:
    data = load_data()
except Exception as exc:
    st.error("The dashboard could not load its data files.")
    st.code(str(exc))
    st.info("Keep app.py beside a folder named 'data' containing all nine CSV files.")
    st.stop()

airline = data["airline"].copy()
monthly = data["monthly"].copy()
airport = data["airport"].copy()
causes = data["causes"].copy()
cancellation = data["cancellation"].copy()
year_month = data["year_month"].copy()
status = data["status"].copy()
scatter = data["scatter"].copy()
boxplot = data["boxplot"].copy()

# Convert numeric columns safely
numeric_columns = {
    "airline": ["Total_Flights", "Avg_Departure_Delay", "Avg_Arrival_Delay",
                "Flights_With_Arrival_Data", "Late_Arrivals", "Late_Arrival_Percentage"],
    "monthly": ["MONTH", "Total_Flights", "Avg_Arrival_Delay", "Avg_Departure_Delay",
                "Late_Arrivals", "Flights_With_Arrival_Data", "Late_Arrival_Percentage"],
    "airport": ["Total_Flights", "Avg_Departure_Delay"],
    "causes": ["Total_Delay_Minutes", "Records_With_Data", "Percentage"],
    "cancellation": ["Total_Flights", "Cancelled_Flights", "Cancellation_Rate"],
    "year_month": ["YEAR", "MONTH", "ARR_DELAY"],
    "status": ["Total_Flights", "Percentage"],
    "scatter": ["DEP_DELAY", "ARR_DELAY"],
    "boxplot": ["ARR_DELAY"],
}
for key, cols in numeric_columns.items():
    for col in cols:
        if col in data[key].columns:
            data[key][col] = pd.to_numeric(data[key][col], errors="coerce")

airline = data["airline"]
monthly = data["monthly"]
airport = data["airport"]
causes = data["causes"]
cancellation = data["cancellation"]
year_month = data["year_month"]
status = data["status"]
scatter = data["scatter"]
boxplot = data["boxplot"]

MONTH_NAMES = {
    1: "January", 2: "February", 3: "March", 4: "April",
    5: "May", 6: "June", 7: "July", 8: "August",
    9: "September", 10: "October", 11: "November", 12: "December"
}
monthly["Month_Name"] = monthly["MONTH"].map(MONTH_NAMES)
year_month["Month_Name"] = year_month["MONTH"].map(MONTH_NAMES)

# Sidebar filters
st.sidebar.title("✈️ Flight Filters")
st.sidebar.caption("Filters apply to the relevant charts and tables.")

airline_options = sorted(airline["AIRLINE"].dropna().unique().tolist())
selected_airlines = st.sidebar.multiselect(
    "Airline", airline_options, default=airline_options, help="Select one or more airlines."
)
month_options = sorted(monthly["MONTH"].dropna().astype(int).unique().tolist())
selected_months = st.sidebar.multiselect(
    "Month", month_options, default=month_options,
    format_func=lambda x: MONTH_NAMES.get(int(x), str(x))
)
airport_options = sorted(airport["ORIGIN"].dropna().unique().tolist())
selected_airports = st.sidebar.multiselect(
    "Origin airport", airport_options, default=airport_options
)

airline_f = airline[airline["AIRLINE"].isin(selected_airlines)]
cancellation_f = cancellation[cancellation["AIRLINE"].isin(selected_airlines)]
monthly_f = monthly[monthly["MONTH"].isin(selected_months)]
airport_f = airport[airport["ORIGIN"].isin(selected_airports)]

st.title("✈️ Airline Operations & Flight Delay Dashboard")
st.markdown(
    "An interactive analysis of airline performance, flight delays, "
    "airport operations, delay causes and cancellations."
)
st.caption("Data source: Flight Delay and Cancellation Dataset (2019–2023), Kaggle.")

page = st.sidebar.radio(
    "Navigate dashboard",
    [
        "Dashboard",
        "1. Airline Performance",
        "2. Airport Analysis",
        "3. Delay & Cancellation",
        "4. Time Analysis",
        "5. Data Explorer",
    ],
)

def metric_value(frame, column):
    if column not in frame.columns or frame.empty:
        return 0
    return frame[column].sum()

if page == "Dashboard":
    st.header("Dashboard Overview")
    total_flights = int(status["Total_Flights"].sum())
    completed = int(status.loc[status["Flight_Status"] == "Completed", "Total_Flights"].sum())
    cancelled = int(status.loc[status["Flight_Status"] == "Cancelled", "Total_Flights"].sum())
    diverted = int(status.loc[status["Flight_Status"] == "Diverted", "Total_Flights"].sum())

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total flights", f"{total_flights:,}")
    c2.metric("Completed flights", f"{completed:,}")
    c3.metric("Cancelled flights", f"{cancelled:,}")
    c4.metric("Diverted flights", f"{diverted:,}")

    st.subheader("Flight status distribution")
    col1, col2 = st.columns([1, 1])
    with col1:
        fig = px.pie(status, names="Flight_Status", values="Total_Flights",
                     hole=0.58, title="Flight status")
        fig.update_traces(textposition="inside", textinfo="percent+label")
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig = px.bar(
            airline_f.sort_values("Avg_Arrival_Delay", ascending=False),
            x="AIRLINE", y="Avg_Arrival_Delay",
            title="Average arrival delay by airline",
            labels={"AIRLINE": "Airline", "Avg_Arrival_Delay": "Average arrival delay (minutes)"},
        )
        fig.update_layout(xaxis_tickangle=-35)
        st.plotly_chart(fig, use_container_width=True)

    col3, col4 = st.columns(2)
    with col3:
        fig = px.line(
            monthly_f.sort_values("MONTH"), x="Month_Name", y="Avg_Arrival_Delay",
            markers=True, title="Average arrival delay by month",
            labels={"Month_Name": "Month", "Avg_Arrival_Delay": "Average arrival delay (minutes)"},
        )
        st.plotly_chart(fig, use_container_width=True)
    with col4:
        fig = px.bar(
            causes.sort_values("Total_Delay_Minutes", ascending=True),
            x="Total_Delay_Minutes", y="Delay_Cause", orientation="h",
            title="Recorded delay minutes by cause",
            labels={"Total_Delay_Minutes": "Recorded delay minutes", "Delay_Cause": "Delay cause"},
        )
        st.plotly_chart(fig, use_container_width=True)

elif page == "1. Airline Performance":
    st.header("1. Airline Performance")
    st.write("Compare average delays, late arrivals and cancellation rates across airlines.")
    c1, c2 = st.columns(2)
    with c1:
        fig = px.bar(
            airline_f.sort_values("Avg_Arrival_Delay", ascending=True),
            x="Avg_Arrival_Delay", y="AIRLINE", orientation="h",
            title="Average arrival delay by airline",
            labels={"Avg_Arrival_Delay": "Average arrival delay (minutes)", "AIRLINE": "Airline"},
        )
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        fig = px.bar(
            airline_f.sort_values("Late_Arrival_Percentage", ascending=True),
            x="Late_Arrival_Percentage", y="AIRLINE", orientation="h",
            title="Late-arrival percentage by airline",
            labels={"Late_Arrival_Percentage": "Late arrivals (%)", "AIRLINE": "Airline"},
        )
        st.plotly_chart(fig, use_container_width=True)

    fig = px.bar(
        cancellation_f.sort_values("Cancellation_Rate", ascending=True),
        x="Cancellation_Rate", y="AIRLINE", orientation="h",
        title="Cancellation rate by airline",
        labels={"Cancellation_Rate": "Cancellation rate (%)", "AIRLINE": "Airline"},
    )
    st.plotly_chart(fig, use_container_width=True)
    st.subheader("Arrival delay distribution by airline")

    boxplot_f = boxplot[boxplot["AIRLINE"].isin(selected_airlines)]

    fig = px.box(
        boxplot_f,
        x="AIRLINE",
        y="ARR_DELAY",
        title="Arrival delay distribution by airline",
        labels={
            "AIRLINE": "Airline",
            "ARR_DELAY": "Arrival delay (minutes)"
        }
    )

    fig.update_layout(xaxis_tickangle=-45)

    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(airline_f, use_container_width=True, hide_index=True)

elif page == "2. Airport Analysis":
    st.header("2. Airport Analysis")
    st.write("Explore average departure delays across origin airports. The exported table includes airports with at least 500 flights.")
    top_n = st.slider("Number of airports to display", min_value=5, max_value=max(5, min(30, len(airport_f))), value=min(10, max(5, len(airport_f))))
    top_airports = airport_f.sort_values("Avg_Departure_Delay", ascending=False).head(top_n)
    fig = px.bar(
        top_airports.sort_values("Avg_Departure_Delay", ascending=True),
        x="Avg_Departure_Delay", y="ORIGIN", orientation="h",
        hover_data=["ORIGIN_CITY", "Total_Flights"],
        title=f"Top {top_n} origin airports by average departure delay",
        labels={"Avg_Departure_Delay": "Average departure delay (minutes)", "ORIGIN": "Airport"},
    )
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(airport_f.sort_values("Avg_Departure_Delay", ascending=False),
                 use_container_width=True, hide_index=True)

elif page == "3. Delay & Cancellation":
    st.header("3. Delay & Cancellation Analysis")
    c1, c2 = st.columns(2)
    with c1:
        fig = px.bar(
            causes.sort_values("Total_Delay_Minutes", ascending=True),
            x="Total_Delay_Minutes", y="Delay_Cause", orientation="h",
            color="Percentage", title="Total recorded delay minutes by cause",
            hover_data=["Records_With_Data", "Percentage"],
            labels={"Total_Delay_Minutes": "Recorded delay minutes", "Delay_Cause": "Cause"},
        )
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        fig = px.bar(
            cancellation_f.sort_values("Cancellation_Rate", ascending=True),
            x="Cancellation_Rate", y="AIRLINE", orientation="h",
            title="Cancellation rate by airline",
            labels={"Cancellation_Rate": "Cancellation rate (%)", "AIRLINE": "Airline"},
        )
        st.plotly_chart(fig, use_container_width=True)

    fig = px.pie(status, names="Flight_Status", values="Total_Flights",
                 hole=0.55, title="Flight status distribution")
    fig.update_traces(textposition="inside", textinfo="percent+label")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Delay-cause percentages describe recorded delay minutes in the cause fields, not every flight in the dataset.")

elif page == "4. Time Analysis":
    st.header("4. Time Analysis")
    c1, c2 = st.columns(2)
    with c1:
        fig = px.line(
            monthly_f.sort_values("MONTH"), x="Month_Name", y="Avg_Arrival_Delay",
            markers=True, title="Average arrival delay by month (all years combined)",
            labels={"Month_Name": "Month", "Avg_Arrival_Delay": "Average arrival delay (minutes)"},
        )
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        fig = px.line(
            monthly_f.sort_values("MONTH"), x="Month_Name", y="Avg_Departure_Delay",
            markers=True, title="Average departure delay by month (all years combined)",
            labels={"Month_Name": "Month", "Avg_Departure_Delay": "Average departure delay (minutes)"},
        )
        st.plotly_chart(fig, use_container_width=True)

    pivot = year_month.pivot(index="YEAR", columns="MONTH", values="ARR_DELAY")
    pivot = pivot.reindex(columns=sorted(pivot.columns))
    fig = go.Figure(data=go.Heatmap(
        z=pivot.values,
        x=[MONTH_NAMES.get(int(m), str(m)) for m in pivot.columns],
        y=pivot.index.astype(str),
        colorscale="RdYlGn_r",
        colorbar={"title": "Avg arrival delay (min)"},
        hovertemplate="Year: %{y}<br>Month: %{x}<br>Average delay: %{z:.2f} min<extra></extra>",
    ))
    fig.update_layout(title="Average arrival delay by year and month", xaxis_title="Month", yaxis_title="Year")
    st.plotly_chart(fig, use_container_width=True)

elif page == "5. Data Explorer":
    st.header("5. Data Explorer")
    st.write("Explore the exported analysis tables and sample-level data used in this dashboard.")
    table_labels = {
        "Airline analysis": "airline",
        "Monthly analysis": "monthly",
        "Airport analysis": "airport",
        "Delay causes": "causes",
        "Cancellation analysis": "cancellation",
        "Year-month analysis": "year_month",
        "Flight status": "status",
        "Scatter sample (up to 10,000 points)": "scatter",
        "Boxplot sample": "boxplot",
    }
    selected_table = st.selectbox("Choose a table", list(table_labels.keys()))
    selected_data = data[table_labels[selected_table]]
    st.caption(f"{len(selected_data):,} rows × {len(selected_data.columns)} columns")
    st.dataframe(selected_data, use_container_width=True, hide_index=True)
    csv = selected_data.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download this table as CSV",
        data=csv,
        file_name=f"{table_labels[selected_table]}.csv",
        mime="text/csv",
    )

st.sidebar.divider()
st.sidebar.caption("Built with Python, Pandas, Plotly and Streamlit.")
