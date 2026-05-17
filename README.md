# 🔄 ETL Sales Data Pipeline

![Python](https://img.shields.io/badge/Python-3.14-blue?style=flat&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=flat&logo=pandas)
![MySQL](https://img.shields.io/badge/MySQL-8.x-4479A1?style=flat&logo=mysql)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.x-red?style=flat)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat)

An automated **ETL (Extract → Transform → Load)** pipeline that processes raw e-commerce sales data from a CSV file, cleans and transforms it using Pandas, and loads it into a MySQL database — scheduled to run daily automatically.

---

## 📌 Project Overview

| Property | Details |
|---|---|
| **Dataset** | Amazon India E-Commerce Sales (Kaggle) |
| **Raw Rows** | 1,28,975 |
| **Cleaned Rows** | 1,21,180 |
| **Columns Processed** | 24 → 21 |
| **Schedule** | Daily at midnight |
| **Database** | MySQL (`sales_etl`) |

---

## 🏗️ Pipeline Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│                 │     │                 │     │                 │
│   CSV File      │────▶│  Transform      │────▶│  MySQL DB       │
│  (Raw Data)     │     │  (Pandas)       │     │  (sales_data)   │
│  128,975 rows   │     │  Clean & Process│     │  121,180 rows   │
│                 │     │                 │     │                 │
└─────────────────┘     └─────────────────┘     └─────────────────┘
         ▲                                                │
         │          ┌─────────────────┐                  │
         └──────────│  Daily          │──────────────────┘
                    │  Scheduler      │
                    │  (midnight)     │
                    └─────────────────┘
```

---

## ⚙️ What Each Step Does

### 📥 Extract (`etl/extract.py`)
- Reads raw e-commerce sales CSV file using Pandas
- Displays column info, shape, and null value counts for inspection

### 🔧 Transform (`etl/transform.py`)
| Operation | Details |
|---|---|
| Drop irrelevant columns | `Unnamed: 22`, `promotion-ids`, `fulfilled-by`, `index` |
| Remove null rows | 7,795 rows dropped (missing `Amount` / `currency`) |
| Fill remaining nulls | `Courier Status`, `ship-city/state/country` → `'Unknown'` |
| Date conversion | String → proper `datetime` format |
| Column standardization | Lowercase, underscores, strip spaces |
| Data type fixing | `qty` → int, `amount` → float |
| Derived column | `total_value = qty × amount` |

### 📤 Load (`etl/load.py`)
- Connects to MySQL using SQLAlchemy
- Loads 1,21,180 rows into `sales_data` table in chunks of 1,000
- Verifies row count after insertion

### ⏰ Scheduler (`pipeline_scheduler.py`)
- Runs the full pipeline daily at midnight automatically
- Uses Python `schedule` library (lightweight, no external services needed)

---

## 📁 Project Structure

```
etl_sales_pipeline/
│
├── etl/
│   ├── extract.py            # CSV reading and inspection
│   ├── transform.py          # Data cleaning and transformation
│   └── load.py               # MySQL loading and verification
│
├── dags/
│   └── pipeline_dag.py       # Apache Airflow DAG (reference)
│
├── main.py                   # Run pipeline once manually
├── pipeline_scheduler.py     # Daily automated scheduler
├── config.py                 # Database configuration
├── requirements.txt          # Python dependencies
└── README.md
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| **Python** | Core programming language |
| **Pandas** | Data extraction and transformation |
| **SQLAlchemy** | ORM for database interaction |
| **PyMySQL** | MySQL database driver |
| **MySQL** | Data warehouse / storage |
| **Schedule** | Lightweight Python job scheduler |

---

## 🚀 Setup & Run

### 1. Clone the repository
```bash
git clone https://github.com/your-username/etl-sales-pipeline.git
cd etl-sales-pipeline
```

### 2. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure database
- Create a MySQL database named `sales_etl`
- Update `config.py` with your MySQL credentials

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",
    "database": "sales_etl"
}
```

### 5. Add dataset
- Download the dataset from [Kaggle](https://www.kaggle.com/datasets/datacertlaboratories/e-commerce-sales-dataset)
- Rename to `sales_data.csv` and place inside `data/` folder

### 6. Run the pipeline

```bash
# Run once manually
python main.py

# Run with daily scheduler
python pipeline_scheduler.py
```

---

## 📊 Sample Output

```
Loading CSV file...
Data loaded successfully! Total rows: 128975

Starting transformation. Initial rows: 128975
Dropped irrelevant columns.
Removed 7795 rows with missing Amount/currency.
Filled missing values with 'Unknown'.
Converted Date column to datetime. Invalid dates: 0
Transformation complete! Final rows: 121180

Connecting to MySQL database...
Database connection successful.
Loading 121180 rows into table 'sales_data'...
Data loaded successfully into 'sales_data' table.
Verification: 121180 rows found in database.
Pipeline completed successfully.
```

---

## 💡 Key Learnings

- Designing a modular ETL pipeline with separation of concerns
- Handling real-world messy data — nulls, mixed types, inconsistent formats
- Using SQLAlchemy ORM for efficient bulk database operations
- Automating data workflows with a Python scheduler
- Understanding the foundation of data engineering pipelines

---

## 📄 License
This project is open source and available under the [MIT License](LICENSE).
