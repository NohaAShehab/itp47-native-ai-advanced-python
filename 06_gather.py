import asyncio
import time

from api import fetch


async def main() -> None:
    start = time.perf_counter()
    a, b = await asyncio.gather(
        fetch("rag", 0.3),
        fetch("chunks", 0.2),
    )
    print(a, b, f"{time.perf_counter() - start:.1f} s")


asyncio.run(main())
