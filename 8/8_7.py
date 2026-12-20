from itertools import product
k=0
for s in product('0123456789ABCDEF',repeat=4):
    if s[0]!='0' and s.count('3')==1:
        if all(s[i]!=s[i+1] for i in range(3)):
            k+=1
print(k)