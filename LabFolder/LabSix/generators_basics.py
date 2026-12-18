"""Lab 6 - Generators: lazy, memory-efficient iteration."""
import sys
from itertools import islice

# 1. A generator function: yield pauses and keeps its state
def count_up(n):
    for i in range(n):
        yield i

gen = count_up(3)
print(next(gen), next(gen), next(gen))      # 0 1 2
# next(gen) now raises StopIteration

# 2. Generators are exhausted after one pass
g = count_up(3)
print(list(g))      # [0, 1, 2]
print(list(g))      # []  (already used up)

# 3. Generator expression vs list comprehension
squares_list = [x * x for x in range(1_000_000)]
squares_gen = (x * x for x in range(1_000_000))
print("list     :", sys.getsizeof(squares_list), "bytes")
print("generator:", sys.getsizeof(squares_gen), "bytes")

# 4. Infinite generators are safe because values are lazy
def naturals():
    n = 0
    while True:
        yield n
        n += 1

print(list(islice(naturals(), 5)))          # [0, 1, 2, 3, 4]

# 5. yield from: delegate to another iterable
def chain(*iterables):
    for it in iterables:
        yield from it

print(list(chain([1, 2], "ab", range(2))))  # [1, 2, 'a', 'b', 0, 1]

# 6. send(): push a value INTO a generator
def running_total():
    total = 0
    while True:
        value = yield total
        total += value

acc = running_total()
next(acc)                                   # prime it
print(acc.send(10), acc.send(5))            # 10 15

# 7. Chunking: how pandas read_csv(chunksize=...) works conceptually
def chunks(iterable, size):
    it = iter(iterable)
    while batch := list(islice(it, size)):
        yield batch

print(list(chunks(range(7), 3)))            # [[0, 1, 2], [3, 4, 5], [6]]
