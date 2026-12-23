# 🚀 MongoDB ETL — Data Engineering Project

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

## 📌 Project Overview

An end-to-end Data Engineering project designed to extract, transform, and consolidate heterogeneous data sources into a unified MongoDB data warehouse.

The project combines automated ETL processing, data cleaning, NoSQL storage, analytical queries, execution monitoring, and interactive data visualization.

## 🎯 Project Objectives

- Extract data from multiple heterogeneous sources.
- Clean, standardize, and validate raw data.
- Remove duplicate records.
- Consolidate data into MongoDB.
- Automate ETL pipeline execution.
- Monitor pipeline performance and execution status.
- Provide business insights through an interactive dashboard.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | ETL pipeline development |
| Pandas | Data cleaning and transformation |
| MongoDB | NoSQL data warehouse |
| SQLite | Relational customer database |
| Open-Meteo API | Real-time weather data source |
| Docker | Containerization |
| Streamlit | Interactive dashboard |
| Git & GitHub | Version control |

## 🏗️ System Architecture

```text
+------------------+
| CSV Sales Data   |------+
+------------------+      |
                          |
+------------------+      v
| Open-Meteo API   |--> Python ETL Pipeline
+------------------+      |
                          |
+------------------+      |
| SQLite Customers |------+
+------------------+      |
                          v
                 Data Transformation
                          |
                          v
                   MongoDB Warehouse
                     /           \
                    v             v
              Analytics      Pipeline Logs
                    |
                    v
             Streamlit Dashboard
```

## 📂 Project Structure

```text
mongodb_etl_project/
├── data/
│   └── sales.csv
├── database/
│   └── customers.db
├── .env.example
├── .gitignore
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
├── transform.py
└── README.md
```

## 🔄 ETL Pipeline

### 1. Extract

Data is extracted from three different sources:

- CSV sales dataset.
- SQLite customer database.
- Open-Meteo REST API.

### 2. Transform

The following transformations are applied:

- Standardization of column names.
- Text cleaning and normalization.
- Duplicate removal.
- Missing value management.
- Date format standardization.
- Numeric data conversion.
- Sales revenue calculation.
- Addition of metadata fields.

Revenue calculation:

```text
total_amount = quantity × unit_price
```

### 3. Load

The transformed data is loaded into MongoDB collections:

- `unified_warehouse`
- `pipeline_logs`

## 🗄️ MongoDB Collections

### unified_warehouse

Stores three document types:

| Record Type | Source |
|---|---|
| sale | CSV |
| customer | SQLite |
| weather | REST API |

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

### pipeline_logs

Stores pipeline execution information:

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

## ⚙️ Installation and Configuration

### Prerequisites

- Python 3.10 or newer
- MongoDB Community Server, MongoDB Atlas, or Docker
- Internet connection
- Git or GitHub Desktop

### Step 1 — Clone the repository

```bash
git clone https://github.com/AhmedBransi/mongodb_etl_project.git
cd mongodb_etl_project
```

Alternatively, download the repository as a ZIP file or clone it using GitHub Desktop.

### Step 2 — Create a virtual environment

```bash
python -m venv venv
```

### Step 3 — Activate the virtual environment

Windows CMD:

```cmd
venv\Scripts\activate
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5 — Configure environment variables

Create a local `.env` file from the example:

```cmd
copy .env.example .env
```

Example configuration:

```env
MONGO_URI=mongodb://localhost:27017/
MONGO_DB=data_engineering_warehouse
PIPELINE_INTERVAL_MINUTES=5
```

Never commit real credentials or the `.env` file to GitHub.

## 🐳 Start MongoDB with Docker

```bash
docker compose up -d
```

Check running containers:

```bash
docker compose ps
```

Alternatively, use a locally installed MongoDB server.

## ▶️ Run the ETL Pipeline

```bash
python main.py
```

The pipeline performs the following operations:

1. Initializes or resets the SQLite source database.
2. Extracts data from all three sources.
3. Cleans and transforms the extracted data.
4. Loads the processed records into MongoDB.
5. Records execution results in the pipeline logs.

## 📊 Run Analytics

```bash
python analytics.py
```

Available analytical queries:

- Total revenue by product.
- Sales quantity by product.
- Revenue by city.
- Number of sales by city.
- Number of customers by city.
- Latest weather observations.
- Pipeline execution history.

## 📈 Interactive Dashboard

Start the Streamlit dashboard:

```bash
streamlit run dashboard.py
```

Open the application in your browser:

```text
http://localhost:8501
```

The dashboard provides interactive access to analytical results and pipeline monitoring.

## ⏱️ Automated Scheduling

Run the automated ETL scheduler:

```bash
python scheduler.py
```

The default execution interval is five minutes.

The interval can be configured in the local `.env` file:

```env
PIPELINE_INTERVAL_MINUTES=10
```

## 📋 Pipeline Monitoring

Each execution records:

- Execution status.
- Number of processed records.
- Record counts by source.
- Execution duration.
- Success or failure information.

This provides traceability and helps monitor pipeline reliability.

## 🔐 Security and Best Practices

The following files and directories are excluded from the current repository:

- `.env`
- `venv/`
- `__pycache__/`
- `*.pyc`
- `logs/`

Environment-specific configuration should remain local.

Use `.env.example` as a configuration template without sensitive credentials.

## 🚀 Future Improvements

- Apache Airflow orchestration.
- Apache Kafka integration.
- Advanced data quality validation.
- Automated testing.
- CI/CD with GitHub Actions.
- Cloud deployment.
- Real-time data processing.
- Advanced monitoring and alerting.

## 🎓 Skills Demonstrated

- Data Engineering
- ETL Pipeline Development
- Data Integration
- Data Cleaning and Transformation
- NoSQL Database Management
- MongoDB Aggregation
- REST API Integration
- Docker Containerization
- Data Visualization
- Pipeline Automation
- Git Version Control

## 👨‍💻 Author

**Ahmed EL-BRANSI**

- University: Ibn Tofail University
- Program: GLCC
- Academic Project: Data Engineering
- GitHub: [AhmedBransi](https://github.com/AhmedBransi)

---

⭐ If you find this project useful, feel free to star the repository.
