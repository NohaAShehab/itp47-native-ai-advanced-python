import asyncio


async def worker() -> None:
    try:
        print("working...")
        await asyncio.sleep(10)
    except asyncio.CancelledError:
        print("cancelled: saving progress")
        raise                       # finish cancelling
    finally:
        print("finally: connection closed")


async def main() -> None:
    task = asyncio.create_task(worker())
    await asyncio.sleep(0.1)
    task.cancel()                   # a request, not a kill
    try:
        await task
    # except Exception as e: # this is not working as the catched exception
    # is base exception ....
    except asyncio.CancelledError:
        print("task.cancelled() =", task.cancelled())


asyncio.run(main())
