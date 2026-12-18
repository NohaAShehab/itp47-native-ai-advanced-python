import asyncio
import time
from collections.abc import AsyncIterator


async def stream_tokens(answer: str) -> AsyncIterator[str]:
    for token in answer.split():
        await asyncio.sleep(0.1)          # tokens arrive one by one
        yield token


async def main() -> None:
    start = time.perf_counter()
    answer = "Retrieval first, then generation."
    async for token in stream_tokens(answer):
        print(f"{time.perf_counter() - start:.1f} s  {token}")


asyncio.run(main())
