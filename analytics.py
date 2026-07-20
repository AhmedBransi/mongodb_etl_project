from pprint import pprint
from load import get_database

def total_sales_by_product():
    db = get_database()
    pipeline = [
        {"$match": {"record_type": "sale"}},
        {
            "$group": {
                "_id": "$product",
                "quantity_sold": {"$sum": "$quantity"},
                "revenue": {"$sum": "$total_amount"},
            }
        },
        {"$sort": {"revenue": -1}},
    ]
    return list(db["unified_warehouse"].aggregate(pipeline))

def sales_by_city():
    db = get_database()
    pipeline = [
        {"$match": {"record_type": "sale"}},
        {
            "$group": {
                "_id": "$city",
                "number_of_sales": {"$sum": 1},
                "revenue": {"$sum": "$total_amount"},
            }
        },
        {"$sort": {"revenue": -1}},
    ]
    return list(db["unified_warehouse"].aggregate(pipeline))

def customers_by_city():
    db = get_database()
    pipeline = [
        {"$match": {"record_type": "customer"}},
        {"$group": {"_id": "$city", "customers": {"$sum": 1}}},
        {"$sort": {"customers": -1}},
    ]
    return list(db["unified_warehouse"].aggregate(pipeline))

def latest_weather():
    db = get_database()
    pipeline = [
        {"$match": {"record_type": "weather"}},
        {"$sort": {"event_date": -1}},
        {"$limit": 1},
        {
            "$project": {
                "_id": 0,
                "city": 1,
                "event_date": 1,
                "temperature_c": 1,
                "humidity_percent": 1,
                "wind_speed_kmh": 1,
            }
        },
    ]
    return list(db["unified_warehouse"].aggregate(pipeline))

if __name__ == "__main__":
    print("\nRevenue by product:")
    pprint(total_sales_by_product())

    print("\nSales by city:")
    pprint(sales_by_city())

    print("\nCustomers by city:")
    pprint(customers_by_city())

    print("\nLatest weather:")
    pprint(latest_weather())
