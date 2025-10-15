# Imports all CSV files into SQLite database
# Each CSV becomes a separate table like the project requires


import sqlite3
import pandas as pd
import os

print("Starting database import process...")
print("This will create SQLite database with all our CSV files as tables")

db_path = "air.db"
data_dir = "data"

# Connect to SQLite database
conn = sqlite3.connect(db_path)
print(f"Connected to database: {db_path}")

# Import each CSV file as a separate table
for fname in os.listdir(data_dir):
    if fname.endswith(".csv"):
        table_name = os.path.splitext(fname)[0]
        csv_path = os.path.join(data_dir, fname)
        
        print(f"Importing {fname} -> {table_name} table")
        
        try:
            df = pd.read_csv(csv_path)
            df.to_sql(table_name, conn, if_exists="replace", index=False)
            print(f"  ✓ Success! Added {len(df)} rows")
        except Exception as e:
            print(f"  ✗ Error: {e}")

# Show what we have in the database
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

print("\nFinal database tables:")
for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table[0]}")
    count = cursor.fetchone()[0]
    print(f"  - {table[0]}: {count} rows")

# Save  and close connection
conn.commit()
conn.close()
print("\nDatabase import completed! Ready for queries.")