import asyncio
import time

import httpx

from server import serve

IDS = [f"doc-{i}" for i in range(10)]


async def one_by_one(client: httpx.AsyncClient) -> int:
    ok = 0
    for doc_id in IDS:
        r = await client.get(f"/docs/{doc_id}")
        ok += r.status_code == 200
    return ok


async def all_at_once(client: httpx.AsyncClient) -> int:
    requests = [client.get(f"/docs/{d}") for d in IDS]
    responses = await asyncio.gather(*requests)
    return sum(r.status_code == 200 for r in responses)


async def main() -> None:
    with serve(delay=0.2) as base:                   # each answer takes 0.2 s
        async with httpx.AsyncClient(base_url=base) as client:
            for fn in (one_by_one, all_at_once):
                start = time.perf_counter()
                ok = await fn(client)
                print(f"{fn.__name__:11} {ok} docs in {time.perf_counter() - start:.2f} s")


asyncio.run(main()) # start event loop (one time at first)
