import sqlite3
from pathlib import Path

# Define the database path
DB_PATH = Path(__file__).parent / "reviews.db"

# This code runs EXACTLY ONCE when the module is first imported
print("--- Initializing Persistent DB Connection ---")
connection = sqlite3.connect(str(DB_PATH), check_same_thread=False)

# Allows accessing columns by name (e.g., row["id"])
connection.row_factory = sqlite3.Row


def init_db():
    """Run this once to ensure tables exist."""
    with connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS reviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                store_name VARCHAR(50),
                rating VARCHAR(5) DEFAULT "",
                number_of_reviews SMALLINT DEFAULT 0
            )
        """)


# Make sure the table exists immediately upon import
init_db()
