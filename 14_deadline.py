import asyncio

DELAYS = {"rag": 0.1, "eval": 0.3, "chunks": 0.6, "slow": 5.0}


async def fetch_all(limit: float, deadline: float) -> dict[str, str]:
    results: dict[str, str] = {}

    async def one(doc_id: str) -> None:
        try:
            async with asyncio.timeout(limit):           # each request
                await asyncio.sleep(DELAYS[doc_id])
                results[doc_id] = "ok"
        except TimeoutError:
            results[doc_id] = "timed out"

    #
    try:
        async with asyncio.timeout(deadline):            # the whole batch
            async with asyncio.TaskGroup() as tg:
                for doc_id in DELAYS:
                    tg.create_task(one(doc_id))
    except TimeoutError:
        results["(batch)"] = "deadline hit"
    return results


async def main() -> None:
    print(await fetch_all(limit=0.5, deadline=2.0))
    print(await fetch_all(limit=10, deadline=1.0))


asyncio.run(main())
