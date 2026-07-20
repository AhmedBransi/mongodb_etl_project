import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
MONGO_DB = os.getenv("MONGO_DB", "data_engineering_warehouse")

WEATHER_LATITUDE = float(os.getenv("WEATHER_LATITUDE", "34.2610"))
WEATHER_LONGITUDE = float(os.getenv("WEATHER_LONGITUDE", "-6.5802"))
WEATHER_CITY = os.getenv("WEATHER_CITY", "Kenitra")

PIPELINE_INTERVAL_MINUTES = int(os.getenv("PIPELINE_INTERVAL_MINUTES", "5"))

SALES_CSV_PATH = os.path.join("data", "sales.csv")
SQLITE_DB_PATH = os.path.join("database", "customers.db")
LOG_FILE_PATH = os.path.join("logs", "pipeline.log")
