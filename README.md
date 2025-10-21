# Atlanta Weather Dashboard - Final Project

A complete web scraping and dashboard project that collects weather data, stores it in a database, and displays it through an interactive dashboard.

## 📁 Project Structure
atlanta_air_dashboard/
├── data/ # CSV data files
│ ├── atlanta_air_quality.csv
│ ├── weather_alerts.csv
│ └── city_info.csv
├── webscrape_air_quality.py # Program 1: Web scraping
├── create_sample_tables.py # Creates additional tables
├── import_to_db.py # Program 2: Database import
├── query_data.py # Program 3: Database queries
├── app.py # Program 4: Dashboard
├── requirements.txt # Dependencies
├── air.db # SQLite database (generated)
└── README.md # 


##  Quick Start

### 1. Installation

```bash
1# Clone the repository
2# Create virtual environment 
3# Install dependencies
pip install -r requirements.txt



 *** 2. Run the Project
python3 webscrape_air_quality.py
python3 create_sample_tables.py
python3 import_to_db.py
streamlit run app.py


@@ then open http://127.0.0.1:8050 in your browser.


## Features
- Sample weather data generation
- SQLite database with multiple tables
- SQL JOIN query demonstrations
- Interactive charts and filters
- 3 different visualization types

## 📸 Screenshots

## Technologies Used
- Python, Pandas, Streamlit
- SQLite, Plotly
- Sample data generation

app link on stre streamlit
( https://atlanta-weather-dashboard-jjj8gjct7y5zvxpzkjeuze.streamlit.app)

Author: Mohammed Ahmed