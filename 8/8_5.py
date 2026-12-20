from itertools import product
k=0
for s in product('0123456789ABCDE',repeat=5):
    if s[0]!='0' and s.count('8')==1 and sum(c in 'ABCDE' for c in s)>=2:
        k+=1
print(k)