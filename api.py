import asyncio


async def fetch(doc_id: str, seconds: float = 0.2) -> str:
    """Stand-in for a network call: wait, then answer or fail."""
    print(f"start {doc_id}")
    await asyncio.sleep(seconds)
    if doc_id.startswith("missing"):
        raise LookupError(f"{doc_id}: 404")
    print(f"end   {doc_id}")
    return doc_id.upper()
