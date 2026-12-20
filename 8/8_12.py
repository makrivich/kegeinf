from itertools import product
n=0
for s in product('АГИЛМОРТ',repeat=5):
    n+=1
    if n%2==0 and s[0] not in 'АГ' and s.count('Р')>=2:
        print(n)
        break