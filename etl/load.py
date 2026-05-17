from sqlalchemy import create_engine, text
from config import DB_URL

def load_data(df):
    print("Connecting to MySQL database...")

    engine = create_engine(DB_URL)

    # --- Step 1: Test connection ---
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    print("Database connection successful.")

    # --- Step 2: Load dataframe into MySQL table ---
    print(f"Loading {len(df)} rows into table 'sales_data'...")

    df.to_sql(
        name='sales_data',        # table name
        con=engine,
        if_exists='replace',      # table already hai toh replace karo
        index=False,              # dataframe index ko column mat banana
        chunksize=1000            # 1000 rows at a time insert karo (memory safe)
    )

    print("Data loaded successfully into 'sales_data' table.")

    # --- Step 3: Verify — count rows in DB ---
    with engine.connect() as conn:
        result = conn.execute(text("SELECT COUNT(*) FROM sales_data"))
        count = result.fetchone()[0]
    print(f"Verification: {count} rows found in database.")

    engine.dispose()
    print("Database connection closed.")