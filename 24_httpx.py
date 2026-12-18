import asyncio

import httpx

from server import serve

Doc = dict[str, str]


async def get_doc(client: httpx.AsyncClient, doc_id: str) -> Doc:
    r = await client.get(f"/docs/{doc_id}")
    r.raise_for_status()                    # 4xx / 5xx -> exception
    data: Doc = r.json()
    return data


async def demo(client: httpx.AsyncClient) -> None:
    print((await get_doc(client, "rag-intro"))["title"])
    for bad in ["missing-7", "broken-3"]:
        try:
            await get_doc(client, bad)
        except httpx.HTTPStatusError as e:
            print(e.response.status_code, e.request.url.path)
    try:
        await client.get("/docs/slow?delay=3", timeout=0.5)
    except httpx.TimeoutException as e:
        print(type(e).__name__, "after 0.5 s")


async def main() -> None:
    with serve(delay=0.1) as base:
        async with httpx.AsyncClient(base_url=base, timeout=2) as client:
            await demo(client)


asyncio.run(main())
