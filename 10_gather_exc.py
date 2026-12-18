import asyncio
import time
from api import fetch


async def main() -> None:
    start = time.perf_counter()
    results = await asyncio.gather(
        fetch("rag", 0.1),
        fetch("missing-7", 0.2),
        fetch("eval", 2),
        return_exceptions=True,          # errors become values
    )
    for r in results:
        print(f"{type(r).__name__:11} {r}")
    print(f"done in {time.perf_counter() - start:.1f} s")



asyncio.run(main())
