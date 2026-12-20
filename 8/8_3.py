from itertools import product
k=0
for s in product('0123456789AB',repeat=6):
    if s[0]!='0' and s.count('B')==1 and sum(c in '02468A' for c in s)==3:
        k+=1
print(k)