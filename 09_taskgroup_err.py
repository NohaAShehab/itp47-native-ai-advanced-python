import asyncio
import time

from api import fetch


async def main() -> None:
    start = time.perf_counter()
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(fetch("rag", 0.1))
            tg.create_task(fetch("missing-7", 0.2))
            tg.create_task(fetch("slow", 2))
            # tg.create_task(fetch("slow", 0.2))
    except* LookupError as group:
        print("failed:", [str(e) for e in group.exceptions])
    print(f"done in {time.perf_counter() - start:.1f} s")


asyncio.run(main())
