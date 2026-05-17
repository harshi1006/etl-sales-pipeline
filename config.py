# config.py
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "root",  # apna password daalo
    "database": "sales_etl"
}

DB_URL = f"mysql+pymysql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}/{DB_CONFIG['database']}"

CSV_PATH = "data/sales_data.csv"