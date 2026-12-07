from functools import *


@lru_cache(None)
def f(n):
  if n>80000:
    return 100
  if n<=80000:
    return f(n+1)*n


for i in range(80005, 45, -1):
  f(i)

print((f(50)//100+f(53))//f(55))