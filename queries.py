from database import connection


# CREATE: Add a new store to the database
def create_store(store_name: str):
    with connection:  # Use 'with' for automatic commit/rollback
        connection.execute(
            "INSERT INTO reviews (store_name, rating, number_of_reviews) VALUES (?, ?, ?)",
            (store_name, "", 0),
        )
    print(f"Store added: {store_name}")


# UPDATE: Update the rating and number of reviews for a store
def update_store_details(store_name: str, rating: str, number_of_reviews: int):
    with connection:
        connection.execute(
            "UPDATE reviews SET rating = ?, number_of_reviews = ? WHERE store_name = ?",
            (rating, number_of_reviews, store_name),
        )
    print(f"Updated review details for store: {store_name}")


# READ: Get all store details
def get_all_store_details():
    # You don't strictly need 'with connection' for SELECTs,
    # but it doesn't hurt.
    cursor = connection.execute("SELECT * FROM reviews")
    rows = cursor.fetchall()

    # Printing for visibility, but usually you'd 'return rows'
    for row in rows:
        print(
            f"Store: {row['store_name']} | Rating: {row['rating']} | Reviews: {row['number_of_reviews']}"
        )
    return rows


# DELETE: Refined
def reset_all_review_details():
    with connection:
        connection.execute("UPDATE reviews SET rating = '', number_of_reviews = 0")
    print("All review details reset.")


def get_all_store_names():
    cursor = connection.execute("SELECT store_name FROM reviews")
    store_names = [row["store_name"] for row in cursor.fetchall()]
    print(f"Store names: {store_names}")
    return store_names
