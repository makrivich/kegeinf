from functools import *


@lru_cache(None)
def f(n):
  if n<5:
    return 44
  if n>4:
    return 4*f(n-4)+4


for i in range(1, 4050):
  f(i)

print(int(f(4048)/f(4036)))