from itertools import product
k=0
for s in product('012345678',repeat=7):
    if s[0] not in '01357' and s[-1] in '036' and '6' in s:
        k+=1
print(k)