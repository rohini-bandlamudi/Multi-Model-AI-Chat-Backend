
import os
from dotenv import load_dotenv


def select_provider(provider_name):

    provider_name = provider_name.strip().lower()

    if provider_name == "openai":
        return "openai"

    elif provider_name == "gemini":
        return "gemini"

    else:
        raise ValueError(
            "Unknown provider. Choose 'openai' or 'gemini'."
        )


def create_gemini_client():

    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key:
        raise ValueError(
            "Gemini API key is missing. "
            "Please add GEMINI_API_KEY to your .env file."
        )

    from google import genai

    return genai.Client(api_key=api_key)
