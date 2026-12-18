import asyncio
import time


async def tokenize(text: str) -> list[str]:
    time.sleep(0.3)      # oops: blocking
    await asyncio.sleep(0.1)
    return text.split()


asyncio.run(tokenize("retrieval then generation"), debug=True)
