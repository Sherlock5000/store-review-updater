data_fetching_prompt = """
You are a precision data agent. 
Target Stores: {store_names}

TASK:
1. Identify the EXACT Google Maps rating and TOTAL review count for each store via https://www.google.com/maps/place/.
2. SOURCE PRIORITIZATION: You must look for the official 'Google Maps' or 'Google Business Profile' data. 
3. VERIFICATION: If you see a rounded number (e.g., '1.8k' or '2.6k'), you must search specifically for the store's "Reviews" page to extract the exact integer.
4. AGGREGATOR BAN: Ignore Justdial, Yelp, and MouthShut counts. If these are the only sources found, return "N/A" rather than providing stale data.
5. AMBIGUITY: If multiple Wakefit stores appear in the same city, ensure the address strictly matches the target location (e.g., MG Road vs. Sector 28).
6. Add the source of the data (e.g., "Google Maps") in the output for each store.

OUTPUT FORMAT:
Return a raw, strictly valid JSON list. No markdown code blocks, no preamble.
[
  {{"store_name": "...", "rating": 4.6, "number_of_reviews": 1793, "source": "Google Maps"}},
]
"""