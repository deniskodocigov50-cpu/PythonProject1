arr = [1, 2, 3]
print(arr)
newarr = list()
for elem in arr:
    newarr.append(elem**2)
print(newarr)

print(list(map(lambda x: x**2, arr)))

arrr = list(range(8+1))
print(arrr)
newarrr = list()
for elem in arrr:
    if elem % 2 == 0:
        newarrr.append(elem)
print(newarrr)

arrr =list(range(8+1))
is_even = lambda x: x % 2 == 0
is_even(2)
print(list(filter(is_even, arrr)))

from functools import reduce

arr = list(range(1, 5 + 1))
multiply = lambda a, b: a * b
print(reduce(multiply, arr))



