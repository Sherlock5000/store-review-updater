import os

from dotenv import find_dotenv, load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


class LLMManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            _ = load_dotenv(find_dotenv())
            google_api_key = os.environ["GOOGLE_API_KEY"]

            cls._instance = ChatGoogleGenerativeAI(
                model="models/gemini-2.5-flash",
                google_api_key=google_api_key,
                model_kwargs={"api_version": "v1"},
            )
        return cls._instance
