
import os
from dotenv import load_dotenv


class ConfigurationError(Exception):
    pass


def get_openai_api_key():

    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY", "").strip()

    if not api_key:
        raise ConfigurationError(
            "OpenAI API key is missing. "
            "Please add OPENAI_API_KEY to your .env file."
        )

    return api_key


def create_openai_client():

    api_key = get_openai_api_key()

    from openai import OpenAI

    client = OpenAI(api_key=api_key)

    return client
