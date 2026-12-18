import asyncio
import time

running = peak = 0

# semaphore, if server max requests is 10 , you need to send task group of 100,
# sending them without taking in cosideration server limit will cause the process to be failed
# so we need to manage sending request across the server capacity ??
# use semaphore, ==> wait for empty slot then use it
async def call_llm(prompt_id: int, limit: asyncio.Semaphore) -> int:
    global running, peak
    async with limit:                     # wait for a free slot
        running += 1
        peak = max(peak, running)
        await asyncio.sleep(0.1)          # the API call
        running -= 1
    return prompt_id


async def main() -> None:
    limit = asyncio.Semaphore(4)          # at most 4 calls at once
    start = time.perf_counter()
    async with asyncio.TaskGroup() as tg:
        for i in range(20):
            tg.create_task(call_llm(i, limit))
    elapsed = time.perf_counter() - start
    print(f"20 calls, at most {peak} at once, {elapsed:.1f} s")


asyncio.run(main())
