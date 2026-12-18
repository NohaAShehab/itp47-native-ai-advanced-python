import asyncio

from api import fetch


async def main() -> None:
    try:
        async with asyncio.timeout(0.5):              # Python 3.11+
            await fetch("slow-model", 2)
    except TimeoutError:
        print("timeout: gave up after 0.5 s")

    try:                                              # one awaitable
        await asyncio.wait_for(fetch("slow-index", 2.0), timeout=0.5)
    except TimeoutError:
        print("wait_for: gave up after 0.5 s")


asyncio.run(main())
