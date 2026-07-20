from typing import Dict
import pandas as pd

def _standardize_text(series: pd.Series) -> pd.Series:
    return (
        series.astype("string")
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .str.title()
    )

def transform_sales(df: pd.DataFrame) -> pd.DataFrame:
    sales = df.copy()

    sales.columns = [column.strip().lower() for column in sales.columns]
    sales = sales.drop_duplicates(subset=["sale_id"], keep="first")

    sales["product"] = _standardize_text(sales["product"])
    sales["category"] = _standardize_text(sales["category"])
    sales["city"] = _standardize_text(sales["city"]).fillna("Unknown")
    sales["currency"] = sales["currency"].astype("string").str.strip().str.upper()

    sales["quantity"] = pd.to_numeric(sales["quantity"], errors="coerce").fillna(0).astype(int)
    sales["unit_price"] = pd.to_numeric(sales["unit_price"], errors="coerce").fillna(0.0)
    sales["sale_date"] = pd.to_datetime(sales["sale_date"], errors="coerce", dayfirst=True)
    sales = sales.dropna(subset=["sale_id", "sale_date"])

    sales["total_amount"] = sales["quantity"] * sales["unit_price"]
    sales["record_type"] = "sale"
    sales["source_system"] = "csv"
    sales["event_date"] = sales["sale_date"]

    return sales[
        [
            "record_type",
            "source_system",
            "sale_id",
            "event_date",
            "product",
            "category",
            "quantity",
            "unit_price",
            "total_amount",
            "currency",
            "customer_id",
            "city",
        ]
    ]

def transform_customers(df: pd.DataFrame) -> pd.DataFrame:
    customers = df.copy()

    customers.columns = [column.strip().lower() for column in customers.columns]
    customers = customers.drop_duplicates(subset=["customer_id"], keep="first")

    customers["full_name"] = _standardize_text(customers["full_name"])
    customers["city"] = _standardize_text(customers["city"]).fillna("Unknown")
    customers["country"] = _standardize_text(customers["country"]).fillna("Unknown")
    customers["email"] = customers["email"].astype("string").str.strip().str.lower()
    customers["registration_date"] = pd.to_datetime(
        customers["registration_date"], errors="coerce"
    )
    customers = customers.dropna(subset=["customer_id"])

    customers["record_type"] = "customer"
    customers["source_system"] = "sqlite"
    customers["event_date"] = customers["registration_date"]

    return customers[
        [
            "record_type",
            "source_system",
            "customer_id",
            "event_date",
            "full_name",
            "email",
            "city",
            "country",
        ]
    ]

def transform_weather(df: pd.DataFrame) -> pd.DataFrame:
    weather = df.copy()

    weather["city"] = _standardize_text(weather["city"])
    weather["observation_time"] = pd.to_datetime(
        weather["observation_time"], errors="coerce"
    )

    numeric_columns = [
        "latitude",
        "longitude",
        "temperature_c",
        "humidity_percent",
        "wind_speed_kmh",
        "weather_code",
    ]
    for column in numeric_columns:
        weather[column] = pd.to_numeric(weather[column], errors="coerce")

    weather["record_type"] = "weather"
    weather["source_system"] = "rest_api"
    weather["event_date"] = weather["observation_time"]

    return weather[
        [
            "record_type",
            "source_system",
            "event_date",
            "city",
            "latitude",
            "longitude",
            "temperature_c",
            "humidity_percent",
            "wind_speed_kmh",
            "weather_code",
        ]
    ]

def transform_all(raw_data: Dict[str, pd.DataFrame]) -> Dict[str, pd.DataFrame]:
    return {
        "sales": transform_sales(raw_data["sales"]),
        "customers": transform_customers(raw_data["customers"]),
        "weather": transform_weather(raw_data["weather"]),
    }
