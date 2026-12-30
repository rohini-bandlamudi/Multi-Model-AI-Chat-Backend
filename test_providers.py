
import unittest

from providers import select_provider


class TestProviderSelection(unittest.TestCase):

    def test_openai_provider(self):
        result = select_provider("openai")
        self.assertEqual(result, "openai")

    def test_gemini_provider(self):
        result = select_provider("gemini")
        self.assertEqual(result, "gemini")

    def test_invalid_provider(self):
        with self.assertRaises(ValueError):
            select_provider("claude")

    def test_provider_case_insensitive(self):
        result = select_provider("OPENAI")
        self.assertEqual(result, "openai")


if __name__ == "__main__":
    unittest.main()
