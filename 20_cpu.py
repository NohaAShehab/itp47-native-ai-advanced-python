import asyncio
import os
import time
from concurrent.futures import Executor, ProcessPoolExecutor


def count_tokens(n: int) -> int:          # pure Python, CPU-bound
    return sum(len(str(i)) for i in range(n))





async def timed(label: str, pool: Executor | None) -> None:
    loop = asyncio.get_running_loop()
    start = time.perf_counter()
    jobs = [loop.run_in_executor(pool, count_tokens, 3_000_000)
            for _ in range(4)]
    await asyncio.gather(*jobs)
    print(f"{label:9} {time.perf_counter() - start:.2f} s")


async def main() -> None:
    print("CPU cores:", os.cpu_count())
    await timed("threads", None)          # default thread pool
    with ProcessPoolExecutor() as pool:
        await timed("processes", pool)


if __name__ == "__main__":                # workers import this file
    asyncio.run(main())
