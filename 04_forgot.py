import asyncio


async def save(doc_id: str) -> str:
    await asyncio.sleep(0.1)
    return f"saved {doc_id}"


async def main() -> None:
    save("rag-intro")                     # forgot await
    result =await save("chunking")
    print("CPu process, no need for await ")# forgot await
    print(result)

res = main()
# print(res)
#
asyncio.run(res)
