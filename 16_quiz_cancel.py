import asyncio
import time

print("CancelledError is an Exception:", issubclass(asyncio.CancelledError, Exception))
print("asyncio.TimeoutError is TimeoutError:", asyncio.TimeoutError is TimeoutError)


async def slow() -> None:
    try:
        await asyncio.sleep(1)
    except asyncio.CancelledError:
        print("slow: cancelled")
        raise


async def boom() -> None:
    await asyncio.sleep(0.1)
    raise ValueError("bad")


async def main() -> None:
    start = time.perf_counter()
    try:
        async with asyncio.timeout(0.2):
            await asyncio.sleep(5)
    except TimeoutError:
        print(f"TimeoutError after {time.perf_counter() - start:.1f} s")
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(slow())
            tg.create_task(boom())
    except* ValueError as g:
        print(type(g).__name__, len(g.exceptions))


asyncio.run(main())
