# Shows how to combine data from multiple tables


import sqlite3
import pandas as pd

def load_air_data(db_path="air.db"):
    """Load the main weather data from database"""
    try:
        conn = sqlite3.connect(db_path)
        df = pd.read_sql_query("SELECT * FROM atlanta_air_quality", conn)
        conn.close()
        return df
    except Exception as e:
        print("Error reading from database:", e)
        return pd.DataFrame()

def run_custom_query(query, db_path="air.db"):
    """Run any SQL query and return results"""
    try:
        conn = sqlite3.connect(db_path)
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df
    except Exception as e:
        print("Query error:", e)
        return pd.DataFrame()

def show_database_tables(db_path="air.db"):
    """Show all tables available in database"""
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        conn.close()
        return [table[0] for table in tables]
    except Exception as e:
        print("Error getting tables:", e)
        return []

if __name__ == "__main__":
    print("Weather Database Query Tool")
    print("=" * 50)
    print("This tool demonstrates SQL JOIN operations")
    
    # Show what tables we have
    tables = show_database_tables()
    print("Available tables:", tables)
    
    # Show sample data
    df = load_air_data()
    if not df.empty:
        print("\nSample weather data:")
        print(df.head())
    
    # Demonstrate JOIN queries like the project requires
    queries = {
        "1 - All Weather Data": "SELECT * FROM atlanta_air_quality",
        "2 - JOIN with Alerts": """
            SELECT w.Date, w.Temperature, w.US_AQI, a.AlertType, a.Severity
            FROM atlanta_air_quality w 
            LEFT JOIN weather_alerts a ON w.Date = a.Date
        """,
        "3 - Filtered JOIN": """
            SELECT w.Date, w.Temperature, w.Humidity, a.AlertType
            FROM atlanta_air_quality w 
            JOIN weather_alerts a ON w.Date = a.Date 
            WHERE a.AlertType != 'None'
        """
    }
    
    print("\n" + "="*50)
    print("DEMONSTRATING SQL JOIN QUERIES:")
    print("="*50)
    
    for name, query in queries.items():
        print(f"\n{name}:")
        print("SQL:", query)
        result = run_custom_query(query)
        print(f"Results ({len(result)} rows):")
        print(result)
        print("-" * 50)