import asyncio


async def fetch_one() -> str:
    await asyncio.sleep(0.1)
    return "doc"


def fetch_sync() -> str:                  # a sync helper...
    return asyncio.run(fetch_one())


async def main() -> None:
    print(fetch_sync())                   # ...called from async code


asyncio.run(main())
