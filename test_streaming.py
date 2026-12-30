
import unittest
import asyncio

from streaming import generate_chunks


async def interrupted_generator():
    yield "This is "
    yield "an interrupted "
    raise RuntimeError("Stream interrupted")


class TestStreaming(unittest.IsolatedAsyncioTestCase):

    async def test_three_chunks(self):
        chunks = []

        async for chunk in generate_chunks():
            chunks.append(chunk)

        self.assertEqual(len(chunks), 3)

    async def test_combine_chunks(self):
        complete_response = ""

        async for chunk in generate_chunks():
            complete_response += chunk

        self.assertEqual(
            complete_response,
            "Python is a programming language."
        )

    async def test_interrupted_stream(self):
        collected = ""

        with self.assertRaisesRegex(
            RuntimeError, "Stream interrupted"
        ):
            async for chunk in interrupted_generator():
                collected += chunk

        self.assertEqual(collected, "This is an interrupted ")


if __name__ == "__main__":
    unittest.main()
