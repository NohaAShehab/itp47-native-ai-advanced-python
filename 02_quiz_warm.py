import asyncio
import time


async def f() -> int:
    return 1


async def main() -> None:
    c = f()
    print(type(c).__name__)
    await c
    start = time.perf_counter()
    await asyncio.sleep(0.5)
    await asyncio.sleep(0.5)
    print(f"{time.perf_counter() - start:.1f}")
    start = time.perf_counter()
    await asyncio.gather(asyncio.sleep(0.5), asyncio.sleep(0.5))
    print(f"{time.perf_counter() - start:.1f}")

asyncio.run(main())
