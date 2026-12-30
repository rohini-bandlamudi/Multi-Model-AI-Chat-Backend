
import unittest
from io import StringIO
from contextlib import redirect_stdout

from chat import handle_chat_response


def exception_fixture():
    raise RuntimeError("Simulated API connection error")


class TestChatResponse(unittest.TestCase):

    def test_valid_response(self):
        output = StringIO()

        with redirect_stdout(output):
            handle_chat_response("Hello! How can I help you?")

        self.assertIn("Hello! How can I help you?", output.getvalue())

    def test_empty_response(self):
        output = StringIO()

        with redirect_stdout(output):
            handle_chat_response("")

        self.assertIn("No response received.", output.getvalue())

    def test_exception_response(self):
        output = StringIO()

        with redirect_stdout(output):
            handle_chat_response(exception_fixture)

        self.assertIn("Simulated API connection error", output.getvalue())


if __name__ == "__main__":
    unittest.main()
