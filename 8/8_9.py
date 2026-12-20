from itertools import product
n=0
ans=0
for s in product('АЗИМНОПРТ',repeat=5):
    n+=1
    if n%2==0 and s[0]=='Н' and s.count('Р')==2:
        ans=n
print(ans)