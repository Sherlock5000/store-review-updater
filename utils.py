import json

from llm_manager import LLMManager
from prompts import data_fetching_prompt
from queries import get_all_store_names, update_store_details


def clean_json_response(raw_string: str) -> str:
    """Removes Markdown code blocks and extra whitespace."""
    s = raw_string.strip()
    if s.startswith("```"):
        # Split lines and remove the first (```json) and last (```)
        lines = s.splitlines()
        if len(lines) > 2:
            return "\n".join(lines[1:-1]).strip()
    return s


def process_store_reviews():
    """Main execution logic for fetching and updating store data."""
    # 1. Initialize
    llm = LLMManager()
    store_names = get_all_store_names()

    if not store_names:
        print("⚠️ No stores found in the database.")
        return

    print(f"📡 Fetching data for: {', '.join(store_names)}")

    # 2. Get AI Response
    raw_response = llm.invoke(data_fetching_prompt.format(store_names=store_names))

    # Handle different LangChain/Gemini response structures
    json_string = (
        raw_response.text if hasattr(raw_response, "text") else raw_response.content
    )

    # 3. Clean and Parse
    cleaned_string = clean_json_response(json_string)

    try:
        response_json = json.loads(cleaned_string)

        for store in response_json:
            print(f"🔄 Syncing: {store['store_name']} | Rating: {store['rating']} | Number of reviews: {store['number_of_reviews']} | Source: {store['source']}")

            update_store_details(
                store_name=store["store_name"],
                rating=str(store["rating"]),
                number_of_reviews=int(store["number_of_reviews"]),
            )
        print("✅ Database successfully updated.")

    except json.JSONDecodeError as e:
        print(f"❌ Failed to parse JSON. Raw output was: {json_string}")
        print(f"Error details: {e}")
