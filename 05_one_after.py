import asyncio
import time

from api import fetch


async def main() -> None:
    start = time.perf_counter()
    a = await fetch("rag", 0.3)
    b = await fetch("chunks", 0.2)
    print(a, b, f"{time.perf_counter() - start:.1f} s")


asyncio.run(main())
