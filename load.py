from datetime import datetime, timezone
from typing import Dict, List, Any

import pandas as pd
from pymongo import MongoClient, ASCENDING, DESCENDING, UpdateOne

from config import MONGO_URI, MONGO_DB

def get_database():
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    client.admin.command("ping")
    return client[MONGO_DB]

def _records_from_dataframe(df: pd.DataFrame) -> List[Dict[str, Any]]:
    clean_df = df.copy()
    clean_df = clean_df.where(pd.notnull(clean_df), None)
    return clean_df.to_dict(orient="records")

def create_indexes(db) -> None:
    warehouse = db["unified_warehouse"]
    warehouse.create_index([("record_type", ASCENDING)])
    warehouse.create_index([("event_date", DESCENDING)])
    warehouse.create_index([("source_system", ASCENDING)])
    warehouse.create_index([("sale_id", ASCENDING)], sparse=True)
    warehouse.create_index([("customer_id", ASCENDING)], sparse=True)
    warehouse.create_index(
        [("city", ASCENDING), ("event_date", DESCENDING)]
    )

    db["pipeline_logs"].create_index([("run_started_at", DESCENDING)])

def load_data(clean_data: Dict[str, pd.DataFrame]) -> Dict[str, int]:
    db = get_database()
    create_indexes(db)
    collection = db["unified_warehouse"]

    counts = {"sales": 0, "customers": 0, "weather": 0}

    sales_ops = []
    for record in _records_from_dataframe(clean_data["sales"]):
        record["loaded_at"] = datetime.now(timezone.utc)
        sales_ops.append(
            UpdateOne(
                {"record_type": "sale", "sale_id": record["sale_id"]},
                {"$set": record},
                upsert=True,
            )
        )
    if sales_ops:
        result = collection.bulk_write(sales_ops)
        counts["sales"] = result.upserted_count + result.modified_count + result.matched_count

    customer_ops = []
    for record in _records_from_dataframe(clean_data["customers"]):
        record["loaded_at"] = datetime.now(timezone.utc)
        customer_ops.append(
            UpdateOne(
                {"record_type": "customer", "customer_id": record["customer_id"]},
                {"$set": record},
                upsert=True,
            )
        )
    if customer_ops:
        result = collection.bulk_write(customer_ops)
        counts["customers"] = (
            result.upserted_count + result.modified_count + result.matched_count
        )

    weather_records = _records_from_dataframe(clean_data["weather"])
    for record in weather_records:
        record["loaded_at"] = datetime.now(timezone.utc)
        collection.update_one(
            {
                "record_type": "weather",
                "city": record["city"],
                "event_date": record["event_date"],
            },
            {"$set": record},
            upsert=True,
        )
    counts["weather"] = len(weather_records)

    return counts

def write_pipeline_log(log_document: Dict[str, Any]) -> None:
    db = get_database()
    db["pipeline_logs"].insert_one(log_document)
