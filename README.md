# MongoDB ETL Data Engineering Project

## Project objective

This project implements an ETL pipeline that consolidates data from three source types into a unified MongoDB data warehouse:

1. CSV sales file
2. Public REST weather API (Open-Meteo)
3. SQLite relational customer database

The pipeline cleans, deduplicates, standardizes, and loads the data into MongoDB. It also records every execution in a separate `pipeline_logs` collection and provides analytics queries plus a Streamlit dashboard.

## Architecture

```text
CSV sales --------\
REST weather API ---> Python + Pandas ETL ---> MongoDB unified_warehouse
SQLite customers --/                         \
                                              ---> pipeline_logs
```

## Project structure

```text
mongodb_etl_project/
├── data/
│   └── sales.csv
├── database/
│   └── customers.db
├── logs/
├── analytics.py
├── config.py
├── dashboard.py
├── docker-compose.yml
├── extract.py
├── load.py
├── main.py
├── pipeline.py
├── requirements.txt
├── scheduler.py
├── setup_database.py
└── transform.py
```

## Prerequisites

- Python 3.10 or newer
- MongoDB Community Server, MongoDB Atlas, or Docker
- Internet connection for the Open-Meteo API

## Installation on Windows

### 1. Open the project folder

```bash
cd mongodb_etl_project
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate it

CMD:

```bash
venv\Scripts\activate
```

PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install packages

```bash
pip install -r requirements.txt
```

### 5. Create the environment file

Copy `.env.example` to `.env`:

```bash
copy .env.example .env
```

Default local MongoDB connection:

```env
MONGO_URI=mongodb://localhost:27017/
MONGO_DB=data_engineering_warehouse
```

## Start MongoDB

### Option A: Local MongoDB

Start the MongoDB service installed on your computer.

### Option B: Docker

```bash
docker compose up -d
```

## Run the ETL pipeline

```bash
python main.py
```

The pipeline will:

1. Create/reset the SQLite source database
2. Extract CSV, SQLite, and REST API data
3. Clean and standardize all data
4. Load records into MongoDB
5. Write a success/failure log to `pipeline_logs`

## Run analytics queries

```bash
python analytics.py
```

## Start the dashboard

```bash
streamlit run dashboard.py
```

Then open the local URL displayed by Streamlit, usually:

```text
http://localhost:8501
```

## Run automatically

The default interval is every 5 minutes:

```bash
python scheduler.py
```

Change the interval in `.env`:

```env
PIPELINE_INTERVAL_MINUTES=10
```

## MongoDB collections

### `unified_warehouse`

Contains three document types:

- `record_type: "sale"`
- `record_type: "customer"`
- `record_type: "weather"`

Example sales document:

```json
{
  "record_type": "sale",
  "source_system": "csv",
  "sale_id": "S001",
  "product": "Laptop",
  "quantity": 2,
  "unit_price": 8500,
  "total_amount": 17000,
  "currency": "MAD",
  "city": "Kenitra"
}
```

### `pipeline_logs`

Example:

```json
{
  "status": "success",
  "records_processed": 14,
  "source_counts": {
    "sales": 9,
    "customers": 5,
    "weather": 1
  },
  "duration_seconds": 1.4
}
```

## Transformations applied

- Column names standardized
- Text trimmed and title-cased
- Duplicate sales and customers removed
- Dates converted to a consistent datetime format
- Missing quantity replaced with `0`
- Missing city replaced with `Unknown`
- Numeric columns converted safely
- `total_amount = quantity × unit_price`
- Metadata fields added: `record_type`, `source_system`, `event_date`

## Main MongoDB aggregations

- Revenue and quantity by product
- Revenue and number of sales by city
- Number of customers by city
- Latest weather observation
- Recent pipeline execution history
