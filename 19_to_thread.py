import asyncio
import time

""" 
 if i have task is blocking the working, as it cannot be run as 
 asynic process ---> and I need to run it inside an asynic process 
 so the sol. is to find an assistant that can help with me with this task --
 the assistant is passing the task to another thread 

"""

def read_pdf(name: str) -> str:     # a blocking library call
    time.sleep(0.2)
    return name.removesuffix(".pdf")


async def main() -> None:
    start = time.perf_counter()
    jobs = [asyncio.to_thread(read_pdf, f"report-{i}.pdf")
            for i in range(5)]
    texts = await asyncio.gather(*jobs)
    print(texts, f"{time.perf_counter() - start:.1f} s")


asyncio.run(main())
