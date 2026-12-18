import asyncio

# define co-routine
async def embed(text: str) -> list[float]:
    await asyncio.sleep(0.1)        # stands in for an API call
    return [len(text) / 10, 0.5]


c = embed("hello")                  # nothing runs yet
print(c)
print(asyncio.run(c))               # the event loop runs it

print(asyncio.run(c))