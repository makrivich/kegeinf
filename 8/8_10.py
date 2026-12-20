from itertools import product
n=0
ans=0
for s in product('ЕИОРТЯ',repeat=6):
    n+=1
    if n%2==1 and s[0] not in 'РТЯ' and s.count('И')>=2:
        ans=n
print(ans)