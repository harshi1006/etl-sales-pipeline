import pandas as pd

def transform_data(df):
    print(f"Starting transformation. Initial rows: {len(df)}")

    # --- Step 1: Drop irrelevant columns ---
    cols_to_drop = ['Unnamed: 22', 'promotion-ids', 'fulfilled-by', 'index']
    df = df.drop(columns=cols_to_drop)
    print(f"Dropped irrelevant columns: {cols_to_drop}")

    # --- Step 2: Drop rows where Amount or currency is null ---
    before = len(df)
    df = df.dropna(subset=['Amount', 'currency'])
    print(f"Removed {before - len(df)} rows with missing Amount/currency.")

    # --- Step 3: Fill remaining nulls ---
    df['Courier Status'] = df['Courier Status'].fillna('Unknown')
    df['ship-city']      = df['ship-city'].fillna('Unknown')
    df['ship-state']     = df['ship-state'].fillna('Unknown')
    df['ship-postal-code'] = df['ship-postal-code'].fillna('Unknown')
    df['ship-country']   = df['ship-country'].fillna('Unknown')
    print("Filled missing values with 'Unknown'.")

    # --- Step 4: Convert Date column to proper datetime format ---
    df['Date'] = pd.to_datetime(df['Date'], format='%m-%d-%y', errors='coerce')
    print(f"Converted Date column to datetime. Invalid dates: {df['Date'].isnull().sum()}")

    # --- Step 5: Clean column names (strip spaces, lowercase, replace hyphens) ---
    df.columns = (df.columns
                    .str.strip()
                    .str.lower()
                    .str.replace(' ', '_')
                    .str.replace('-', '_'))
    print(f"Cleaned column names: {df.columns.tolist()}")

    # --- Step 6: Ensure correct data types ---
    df['qty']    = pd.to_numeric(df['qty'], errors='coerce').fillna(0).astype(int)
    df['amount'] = pd.to_numeric(df['amount'], errors='coerce').fillna(0.0).astype(float)
    print("Ensured correct data types for qty and amount.")

    # --- Step 7: Add a derived column — total_value ---
    df['total_value'] = df['qty'] * df['amount']
    print("Added derived column: total_value (qty * amount).")

    print(f"\nTransformation complete! Final rows: {len(df)}")
    print(f"\nSample transformed data:\n{df.head(3)}")
    print(f"\nFinal null check:\n{df.isnull().sum()}")

    return df