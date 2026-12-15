from itertools import batched, chain, count, islice
myc = count(start=100) # I think this object can be used in loop
print(myc, type(myc))
myslice  = islice(myc, 10)
print(myslice, type(myslice))
for i in myslice:
    print(i)

# print(list(islice(count(start=100), 3)))  # [100, 101, 102]
print(list(islice(myc, 3)))  # [110, 111, 112]

# iteration tools --> chain

chain2 =chain(["a", "b"], ("c",), "de", [34, 44])
print(chain2, type(chain2))

print(list(chain2))

### batches
mybatch = batched(range(100),3)
print(mybatch, type(mybatch))
print(list(mybatch))
# print(list(batched(range(7), 3)))

# zip
sss = zip("abc", count())  # initialize iterator of numbers 0
print(list(sss))
# print(list(zip("abc", count())))
print(list(zip("abc", [1, 2], strict=True)))
