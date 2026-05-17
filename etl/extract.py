import pandas as pd
from config import CSV_PATH

def extract_data():
    print("Loading CSV file...")
    
    df = pd.read_csv(CSV_PATH)
    
    print(f"Data loaded successfully! Total rows: {len(df)}")
    print(f"\nColumns found:\n{df.columns.tolist()}")
    print(f"\nFirst 5 rows:\n{df.head()}")
    print(f"\nNull values per column:\n{df.isnull().sum()}")
    
    return df