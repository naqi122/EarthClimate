import pandas as pd

def ingest_data(file_path):
    try:
        file_path = 'data/climate_data.csv'  # Replace with the actual path
        data = pd.read_csv(file_path)
        print(f"Successfully loaded {len(data)} records.")
        return data
    except Exception as e:
        print(f"Error loading data: {e}")
        return None
