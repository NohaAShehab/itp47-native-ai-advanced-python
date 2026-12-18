import asyncio
import time

DELAYS = {"rag": 0.2, "missing-1": 0.1, "chunks": 0.3, "missing-2": 0.2}


async def fetch(doc_id: str) -> str:
    time.sleep(DELAYS[doc_id])
    if doc_id.startswith("missing"):
        raise LookupError(doc_id)
    return doc_id


async def save_report(docs: list[object]) -> None:
    await asyncio.sleep(0.1)
    print("report saved:", len(docs), "docs")


async def main() -> None:
    start = time.perf_counter()
    docs = await asyncio.gather(*(fetch(d) for d in DELAYS),
                                return_exceptions=True)
    elapsed = time.perf_counter() - start
    print(f"fetched {len(docs)}/{len(DELAYS)} in {elapsed:.1f} s")
    asyncio.create_task(save_report(list(docs)))


asyncio.run(main())
