from functools import *


@lru_cache(None)
def f(n):
  if n>=19:
    return f(n-4)+3580
  if n<19:
    return 6*(g(n-7)-36)


@lru_cache(None)
def g(n):
  if n>=248045:
    return n//20+28
  if n<248045:
    return g(n+9)-4


for i in range(248060, 0, -1):
  g(i)

for i in range(1, 680):
  f(i)

print(f(673))