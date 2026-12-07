print('a,b,c,d')
for a in range(2):
  for b in range(2):
    for c in range(2):
      for d in range(2):
        f = ((not a) <= b) and (not (b == c)) or (not(c <= d))
        if f==0:
          print(a, b, c, d)
