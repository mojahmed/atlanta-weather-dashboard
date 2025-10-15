# Dashboard Program
# Interactive weather dashboard using Streamlit
# Shows data visualization and filtering like the project requires

import streamlit as st
import pandas as pd
import plotly.express as px
from query_data import load_air_data, run_custom_query

# Set up the page
st.set_page_config(page_title="Atlanta Weather", page_icon="🌤️")

# Title and description
st.title("🌤️ Atlanta Weather Dashboard")
st.write("""
This is my final project dashboard showing weather data for Atlanta.
I created this to demonstrate web scraping, databases, and data visualization.
""")

# Load the data from our database
df = load_air_data()

if df.empty:
    st.error("No data found. Please run the web scraper and database import first.")
    st.stop()

# Show some basic metrics at the top
st.subheader("Quick Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Days Tracked", len(df))
col2.metric("Avg Temperature", f"{df['Temperature'].mean():.1f}°F")
col3.metric("Avg AQI", f"{df['US_AQI'].mean():.1f}")

# Let users filter the data
st.subheader("Filter Data")
selected_date = st.selectbox("Select a date to view details", df["Date"])

# Temperature range slider
min_temp = int(df["Temperature"].min())
max_temp = int(df["Temperature"].max())
temp_range = st.slider(
    "Select temperature range", 
    min_temp, max_temp, 
    (min_temp, max_temp)
)

# Apply filters
filtered_df = df[
    (df["Temperature"] >= temp_range[0]) & 
    (df["Temperature"] <= temp_range[1])
]

# Create visualizations - need 3 different types for the project
st.subheader("Weather Visualizations")

# Chart 1: Line chart for temperature trend
st.write("**Temperature Over Time**")
fig_temp = px.line(filtered_df, x="Date", y="Temperature", markers=True)
st.plotly_chart(fig_temp, use_container_width=True)

# Chart 2: Bar chart for humidity
st.write("**Humidity Levels**")
fig_humidity = px.bar(filtered_df, x="Date", y="Humidity")
st.plotly_chart(fig_humidity, use_container_width=True)

# Chart 3: Scatter plot for AQI
st.write("**Air Quality Index**")
fig_aqi = px.scatter(filtered_df, x="Date", y="US_AQI", size=[20]*len(filtered_df))
st.plotly_chart(fig_aqi, use_container_width=True)

#JOIN query results - required for the project
st.subheader("Database JOIN Results")
st.write("This shows data joined from weather and alerts tables:")

query = """
SELECT w.Date, w.Temperature, w.US_AQI, w.Humidity, a.AlertType, a.Severity
FROM atlanta_air_quality w 
LEFT JOIN weather_alerts a ON w.Date = a.Date
ORDER BY w.Date
"""

joined_data = run_custom_query(query)
st.dataframe(joined_data, use_container_width=True)

# raw data in expandable section
with st.expander("View Raw Weather Data"):
    st.dataframe(df, use_container_width=True)

# Project info at the bottom
st.markdown("---")
st.markdown("**Final Project - Web Scraping and Dashboard**")
st.markdown("*This project demonstrates: Web scraping + Database + Queries + Dashboard*")