from collections.abc import Iterator

# I need to create iterator --> yield the value once needed
# this function will return with gen object --> that could be used later with iter, next
def countdown(n: int) ->Iterator:
    print("start")
    while n > 0:
        yield n  # this funciton will return with generator object
        n -= 1
    print("done")

gen = countdown(3) # this is generator object
print(type(gen).__name__)
print(next(gen)) # 3
# print(list(gen))


gen2 =  countdown(100)
print(next(gen2))
print(list(gen2))