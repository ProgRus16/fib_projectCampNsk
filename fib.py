""" from functools import lru_cache
import sys

sys.set_int_max_str_digits(100000)

@lru_cache(maxsize=None) 
def fib(n):
    if n > 2: return fib(n//2 + 1) * fib(n - n//2) + fib(n//2)*fib(n - n//2 - 1)
    return [0, 1, 1][n] """

s, e = map(int, input().split())
m = [1, 1]
a = []
while m[-1] < s:
    m.append(m[-1] + m[-2])
while m[-1] <= e:
    a.append(m[-1])
    m.append(m[-1] + m[-2])
if len(a) > 0:
    for ans in a:
        print(ans, end=" ")
else:
    print("В заданном диапазоне нет чисел Фибоначчи")