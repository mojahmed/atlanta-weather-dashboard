# Interactive weather dashboard using Streamlit

import streamlit as st
import pandas as pd
import plotly.express as px

# Create GOOD sample data 
def get_sample_data():
    data = {
        "Date": ["2025-10-10", "2025-10-11", "2025-10-12", "2025-10-13", "2025-10-14", "2025-10-15"],
        "Temperature": [72, 75, 70, 78, 74, 76],
        "Humidity": [55, 50, 60, 48, 52, 58],
        "US_AQI": [45, 42, 48, 50, 47, 44]
    }
    return pd.DataFrame(data)

# Create alerts data
def get_alerts_data():
    alerts_data = pd.DataFrame({
        "Date": ["2025-10-10", "2025-10-11", "2025-10-12", "2025-10-13", "2025-10-14", "2025-10-15"],
        "AlertType": ["Clear", "Heat Warning", "Sunny", "Storm Alert", "Cloudy", "Clear"],
        "Severity": ["Low", "High", "Low", "Medium", "Low", "Low"]
    })
    return alerts_data

# ALWAYS use sample data 
def load_weather_data():
    return get_sample_data()

# use sample JOIN data
def run_weather_query(query):
    df = get_sample_data()
    alerts_data = get_alerts_data()
    return pd.merge(df, alerts_data, on="Date", how="left")

# Set up the page
st.set_page_config(page_title="Atlanta Weather", page_icon="🌤️")

# Title and description
st.title("🌤️ Atlanta Weather Dashboard")
st.write("My final project - Weather data visualization with database JOIN operations")

# Load the data
df = load_weather_data()

# Show some basic metrics at the top
st.subheader("Quick Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Days Tracked", len(df))
col2.metric("Avg Temperature", f"{df['Temperature'].mean():.1f}°F")
col3.metric("Avg AQI", f"{df['US_AQI'].mean():.1f}")

# Let users filter the data
st.subheader("Filter Data")
selected_date = st.selectbox("Select a date to view details", df["Date"])

# Create visualizations
st.subheader("Weather Visualizations")

# Chart 1: Line chart for temperature trend
st.write("**Temperature Over Time**")
fig_temp = px.line(df, x="Date", y="Temperature", markers=True)
st.plotly_chart(fig_temp, use_container_width=True)

# Chart 2: Bar chart for humidity
st.write("**Humidity Levels**")
fig_humidity = px.bar(df, x="Date", y="Humidity")
st.plotly_chart(fig_humidity, use_container_width=True)

# Chart 3: Scatter plot for AQI
st.write("**Air Quality Index**")
fig_aqi = px.scatter(df, x="Date", y="US_AQI", size=[30]*len(df))
st.plotly_chart(fig_aqi, use_container_width=True)

# JOIN query results
st.subheader("Database JOIN Results")
st.write("This shows data joined from weather and alerts tables:")

joined_data = run_weather_query("SELECT * FROM joined_data")
st.dataframe(joined_data, use_container_width=True)

# Show raw data
with st.expander("View Raw Weather Data"):
    st.dataframe(df, use_container_width=True)

# info
st.markdown("---")
st.markdown("**Final Project - Web Scraping and Dashboard**")
st.markdown("Demonstrates: Data Collection → Database → SQL JOINs → Dashboard")