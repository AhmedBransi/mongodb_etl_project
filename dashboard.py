import pandas as pd
import streamlit as st

from analytics import (
    total_sales_by_product,
    sales_by_city,
    customers_by_city,
    latest_weather,
)
from load import get_database

st.set_page_config(
    page_title="MongoDB ETL Dashboard",
    page_icon="📊",
    layout="wide",
)

st.title("MongoDB ETL Data Warehouse Dashboard")
st.caption("CSV + REST API + SQLite → Python/Pandas → MongoDB")

try:
    db = get_database()
    warehouse = db["unified_warehouse"]

    total_sales = warehouse.count_documents({"record_type": "sale"})
    total_customers = warehouse.count_documents({"record_type": "customer"})
    weather_count = warehouse.count_documents({"record_type": "weather"})

    sales_revenue = list(
        warehouse.aggregate(
            [
                {"$match": {"record_type": "sale"}},
                {"$group": {"_id": None, "value": {"$sum": "$total_amount"}}},
            ]
        )
    )
    total_revenue = sales_revenue[0]["value"] if sales_revenue else 0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Sales records", total_sales)
    col2.metric("Customers", total_customers)
    col3.metric("Weather observations", weather_count)
    col4.metric("Total revenue (MAD)", f"{total_revenue:,.2f}")

    st.subheader("Revenue by product")
    product_df = pd.DataFrame(total_sales_by_product())
    if not product_df.empty:
        product_df = product_df.rename(
            columns={
                "_id": "Product",
                "quantity_sold": "Quantity",
                "revenue": "Revenue",
            }
        )
        st.bar_chart(product_df.set_index("Product")["Revenue"])
        st.dataframe(product_df, use_container_width=True)
    else:
        st.info("No sales data available.")

    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("Revenue by city")
        city_df = pd.DataFrame(sales_by_city())
        if not city_df.empty:
            city_df = city_df.rename(
                columns={
                    "_id": "City",
                    "number_of_sales": "Sales",
                    "revenue": "Revenue",
                }
            )
            st.bar_chart(city_df.set_index("City")["Revenue"])
            st.dataframe(city_df, use_container_width=True)

    with col_right:
        st.subheader("Customers by city")
        customers_df = pd.DataFrame(customers_by_city())
        if not customers_df.empty:
            customers_df = customers_df.rename(
                columns={"_id": "City", "customers": "Customers"}
            )
            st.bar_chart(customers_df.set_index("City")["Customers"])
            st.dataframe(customers_df, use_container_width=True)

    st.subheader("Latest weather observation")
    weather = latest_weather()
    if weather:
        row = weather[0]
        w1, w2, w3 = st.columns(3)
        w1.metric("Temperature", f"{row.get('temperature_c', 0)} °C")
        w2.metric("Humidity", f"{row.get('humidity_percent', 0)} %")
        w3.metric("Wind speed", f"{row.get('wind_speed_kmh', 0)} km/h")
        st.write(
            f"City: **{row.get('city')}** — "
            f"Observation time: **{row.get('event_date')}**"
        )
    else:
        st.info("No weather data available.")

    st.subheader("Recent pipeline runs")
    log_rows = list(
        db["pipeline_logs"]
        .find({}, {"_id": 0})
        .sort("run_started_at", -1)
        .limit(20)
    )
    if log_rows:
        st.dataframe(pd.DataFrame(log_rows), use_container_width=True)
    else:
        st.info("No pipeline logs available.")

except Exception as exc:
    st.error(
        "MongoDB connection failed. Start MongoDB, verify the .env file, "
        f"then run the pipeline. Details: {exc}"
    )
