import sys

squares_list = [x * x for x in range(1_000_000)]  # mutable
# saving data in another type
squares_gen = (x * x for x in range(1_000_000))  # generate one value at time
print(type(squares_gen))

print(sys.getsizeof(squares_list), "bytes")
print(sys.getsizeof(squares_gen), "bytes")
print(sum(squares_gen) == sum(squares_list))

print(sum(squares_gen))
