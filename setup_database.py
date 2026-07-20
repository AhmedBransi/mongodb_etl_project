import sqlite3
from pathlib import Path
from config import SQLITE_DB_PATH

CUSTOMERS = [
    ("C001", "Amine El Idrissi", "amine@example.com", "Kenitra", "Morocco", "2026-01-10"),
    ("C002", "Sara Alaoui", "sara@example.com", "Rabat", "Morocco", "2026-02-15"),
    ("C003", "Youssef Benali", "youssef@example.com", "Casablanca", "Morocco", "2026-03-20"),
    ("C004", "Lina Karim", "lina@example.com", "Tanger", "Morocco", "2026-04-05"),
    ("C005", "Omar Naji", "omar@example.com", "Kenitra", "Morocco", "2026-05-18"),
    ("C005", "Omar Naji", "omar@example.com", "Kenitra", "Morocco", "2026-05-18")
]

def create_database() -> None:
    Path(SQLITE_DB_PATH).parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(SQLITE_DB_PATH) as connection:
        cursor = connection.cursor()
        cursor.execute("DROP TABLE IF EXISTS customers")
        cursor.execute(
            """
            CREATE TABLE customers (
                customer_id TEXT,
                full_name TEXT,
                email TEXT,
                city TEXT,
                country TEXT,
                registration_date TEXT
            )
            """
        )
        cursor.executemany(
            """
            INSERT INTO customers (
                customer_id, full_name, email, city, country, registration_date
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            CUSTOMERS
        )
        connection.commit()

    print(f"SQLite database created: {SQLITE_DB_PATH}")

if __name__ == "__main__":
    create_database()
