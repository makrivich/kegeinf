from functools import *


@lru_cache(None)
def f(n):
  if n>10000:
    return n
  if n<10001:
    return 5*f(n+3)


for i in range(10010, 4620, -1):
  f(i)

print(f(4625)//f(4640))