import sys

from database import init_db


def start_sync():
    """Heavy lifting logic encapsulated here."""
    print("🚀 Starting Data Fetching and Update Process...")
    from utils import process_store_reviews

    init_db()
    process_store_reviews()
    print("✅ Process Complete.")


if __name__ == "__main__":
    # Check if the -i (interactive) flag is NOT present
    # sys.flags.interactive is 1 when running with -i
    if not sys.flags.interactive:
        start_sync()
    else:
        # This code only runs when you use `uv run python -i main.py`
        print("--- Interactive Mode ---")
        print("Pre-loaded: connection. Type start_sync() to run manually.")
        init_db()
