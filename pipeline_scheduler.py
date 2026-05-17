# schedule.py
import schedule
import time
from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data

def run_pipeline():
    print("Pipeline started...")
    df = extract_data()
    df = transform_data(df)
    load_data(df)
    print("Pipeline completed successfully.")

# Run every day at midnight
schedule.every().day.at("00:00").do(run_pipeline)

if __name__ == "__main__":
    print("Scheduler is running. Pipeline will execute daily at midnight.")
    run_pipeline()       # ek baar abhi bhi run karo test ke liye
    while True:
        schedule.run_pending()
        time.sleep(60)   # har 60 seconds mein check karo