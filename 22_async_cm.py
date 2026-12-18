import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager


@asynccontextmanager
async def session(name: str) -> AsyncIterator[str]:
    await asyncio.sleep(0.05)             # e.g. open a connection
    print(f"open  {name}")
    try:
        yield name
    finally:
        await asyncio.sleep(0.05)         # e.g. close it politely
        print(f"close {name}")


async def main() -> None:
    async with session("vector-db") as s:
        print("query", s)


asyncio.run(main())
