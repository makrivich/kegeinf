from itertools import product
n=0
ans=0
for s in product('АКЛПШЮ',repeat=5):
    n+=1
    w=''.join(s)
    if w.count('Ю')<=1 and 'ШШ' not in w:
        ans=n
print(ans)