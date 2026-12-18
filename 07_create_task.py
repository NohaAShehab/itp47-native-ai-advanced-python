import asyncio
import time

from api import fetch


async def main() -> None:
    start = time.perf_counter()
    task = asyncio.create_task(fetch("rag", 0.3))  # scheduled
    print("created, done?", task.done())
    b = await fetch("chunks", 0.2)                  # rag runs meanwhile
    a = await task

    c = await fetch("chunks2", 0.4)
    print(a, b,  f"{time.perf_counter() - start:.1f} s")


asyncio.run(main())
