
import sqlite3
from contextlib import closing
from pathlib import Path


def get_connection(database_path):
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database(database_path):
    Path(database_path).parent.mkdir(
        parents=True, exist_ok=True
    )

    with closing(get_connection(database_path)) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY,
                merchant TEXT NOT NULL,
                category TEXT NOT NULL,
                amount_cents INTEGER NOT NULL,
                currency TEXT NOT NULL,
                transaction_date TEXT NOT NULL
            )
        """)

        transactions = [
            (1, "Northstar Grocery", "Groceries",
             8542, "USD", "2026-11-20"),

            (2, "Metro Transit", "Transport",
             350, "USD", "2026-11-21"),

            (3, "Harbour Coffee", "Dining",
             675, "USD", "2026-11-22"),

            (4, "Summit Electronics", "Shopping",
             24999, "USD", "2026-11-23"),

            (5, "Green Valley Market", "Groceries",
             6240, "USD", "2026-11-24"),

            (6, "City Bistro", "Dining",
             4875, "USD", "2026-11-25"),
        ]

        connection.executemany("""
            INSERT OR IGNORE INTO transactions
            (id, merchant, category, amount_cents,
             currency, transaction_date)
            VALUES (?, ?, ?, ?, ?, ?)
        """, transactions)

        connection.commit()
