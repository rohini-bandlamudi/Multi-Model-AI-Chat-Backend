
import unittest
import os
from unittest.mock import patch

from config import get_openai_api_key, ConfigurationError


class TestOpenAIConfiguration(unittest.TestCase):

    @patch("config.load_dotenv")
    @patch.dict(os.environ, {"OPENAI_API_KEY": "test_api_key_123"})
    def test_valid_api_key(self, mock_load):
        api_key = get_openai_api_key()

        self.assertEqual(api_key, "test_api_key_123")

    @patch("config.load_dotenv")
    @patch.dict(os.environ, {}, clear=True)
    def test_missing_api_key(self, mock_load):
        with self.assertRaises(ConfigurationError):
            get_openai_api_key()

    @patch("config.load_dotenv")
    @patch.dict(os.environ, {"OPENAI_API_KEY": "   "})
    def test_empty_api_key(self, mock_load):
        with self.assertRaises(ConfigurationError):
            get_openai_api_key()


if __name__ == "__main__":
    unittest.main()
