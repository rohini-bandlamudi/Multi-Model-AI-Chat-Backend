
import asyncio


async def generate_chunks():

    chunks = ["Python is ", "a programming ", "language."]

    for chunk in chunks:

        await asyncio.sleep(1)

        yield chunk


async def collect_stream():

    complete_response = ""

    async for chunk in generate_chunks():

        print("Received chunk:", chunk)

        complete_response += chunk

    print("\nComplete response:", complete_response)

    return complete_response


if __name__ == "__main__":

    asyncio.run(collect_stream())
