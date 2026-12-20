from itertools import product
k=0
for s in product('0123456',repeat=6):
    if s[0]!='0' and s.count('6')==1:
        if all((int(s[i])+int(s[i+1]))%2==1 for i in range(5)):
            k+=1
print(k)