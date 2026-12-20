from itertools import product
k=0
for s in product('01234',repeat=5):
    if s[0]!='0' and sum(c in '024' for c in s)<=3:
        k+=1
print(k)