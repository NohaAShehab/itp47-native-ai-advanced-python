import asyncio

from api import fetch


async def main() -> None:
    jobs = [fetch("rag", 0.3), fetch("chunks", 0.1),
            fetch("eval", 0.2)]

    for next_done in asyncio.as_completed(jobs): # put the content of the list into a set
        print("got", await next_done)    # fastest first


res = asyncio.run(main())
print(res)

