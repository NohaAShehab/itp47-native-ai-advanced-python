import asyncio
import time


async def bad(i: int) -> None:
    time.sleep(0.2)             # blocks the event loop


async def good(i: int) -> None:
    await asyncio.sleep(0.2)    # lets the others run


async def main() -> None:
    for fn in (bad, good):
        start = time.perf_counter()
        await asyncio.gather(*(fn(i) for i in range(5)))
        elapsed = time.perf_counter() - start
        print(f"{fn.__name__:4} 5 calls in {elapsed:.1f} s")


asyncio.run(main())
