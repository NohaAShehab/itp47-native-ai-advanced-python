import asyncio

from api import fetch
import time

async def main() -> None:
    start = time.perf_counter()
    delays = {"rag": 0.3, "chunks": 0.1, "eval": 0.2}
    async with asyncio.TaskGroup() as tg:
        tasks = {d: tg.create_task(fetch(d, s))
                 for d, s in delays.items()}
    # leaving the block = every task has finished
    print({d: t.result() for d, t in tasks.items()})
    print(f"{time.perf_counter() - start:.1f} s")



asyncio.run(main())
