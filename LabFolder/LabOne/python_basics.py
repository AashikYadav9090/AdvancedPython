from collections import namedtuple, deque

Person = namedtuple('Person', ['name', 'age', 'city'])
data = ['bob', 30, 'london']
p2 = Person._make(data)
print(p2)

de = deque([1, 2, 3])
de.append(4)
de.appendleft(6)
print(de)