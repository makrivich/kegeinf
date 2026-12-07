from functools import *


@lru_cache(None)
def f(n):
  if n<=1:
    return 1
  if n>1:
    return f(n-1)-f(n-2)+5


for i in range(1, 1050):
  f(i)

print(f(1040)-f(1015))