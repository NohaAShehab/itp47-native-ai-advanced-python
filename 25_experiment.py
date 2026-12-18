import asyncio
import statistics
import time

import httpx

from server import serve

N_DOCS, LATENCY, SERVER_LIMIT = 40, 0.1, 10


async def run_once(base: str, concurrency: int) -> tuple[float, int]:
    limit = asyncio.Semaphore(concurrency)
    failed = 0

    async def one(client: httpx.AsyncClient, i: int) -> None:
        nonlocal failed
        async with limit:
            r = await client.get(f"/docs/doc-{i}")
            failed += r.status_code != 200

    start = time.perf_counter()
    async with httpx.AsyncClient(base_url=base, timeout=5) as client:
        async with asyncio.TaskGroup() as tg:
            for i in range(N_DOCS):
                tg.create_task(one(client, i))
    return time.perf_counter() - start, failed


async def main() -> None:
    with serve(delay=LATENCY, max_inflight=SERVER_LIMIT) as base:
        print("concurrency  ideal  median  failed")
        for c in [1, 2, 4, 8, 16, 32]:
            runs = [await run_once(base, c) for _ in range(3)]
            median = statistics.median(t for t, _ in runs)
            ideal = N_DOCS / c * LATENCY
            print(f"{c:>11}  {ideal:5.2f}  {median:6.2f}  {max(f for _, f in runs):>6}")


asyncio.run(main())
