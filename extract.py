import sqlite3
from typing import Dict

import pandas as pd
import requests

from config import (
    SALES_CSV_PATH,
    SQLITE_DB_PATH,
    WEATHER_LATITUDE,
    WEATHER_LONGITUDE,
    WEATHER_CITY,
)

def extract_sales() -> pd.DataFrame:
    """Extract sales data from a CSV file."""
    return pd.read_csv(SALES_CSV_PATH)

def extract_customers() -> pd.DataFrame:
    """Extract customer data from a SQLite relational database."""
    query = "SELECT * FROM customers"
    with sqlite3.connect(SQLITE_DB_PATH) as connection:
        return pd.read_sql_query(query, connection)

def extract_weather() -> pd.DataFrame:
    """Extract current weather from the public Open-Meteo REST API."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": WEATHER_LATITUDE,
        "longitude": WEATHER_LONGITUDE,
        "current": (
            "temperature_2m,relative_humidity_2m,"
            "wind_speed_10m,weather_code"
        ),
        "timezone": "auto",
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    payload: Dict = response.json()
    current = payload.get("current", {})

    if not current:
        raise ValueError("The weather API response contains no current weather data.")

    return pd.DataFrame(
        [
            {
                "city": WEATHER_CITY,
                "latitude": payload.get("latitude"),
                "longitude": payload.get("longitude"),
                "observation_time": current.get("time"),
                "temperature_c": current.get("temperature_2m"),
                "humidity_percent": current.get("relative_humidity_2m"),
                "wind_speed_kmh": current.get("wind_speed_10m"),
                "weather_code": current.get("weather_code"),
            }
        ]
    )

def extract_all() -> Dict[str, pd.DataFrame]:
    return {
        "sales": extract_sales(),
        "customers": extract_customers(),
        "weather": extract_weather(),
    }
