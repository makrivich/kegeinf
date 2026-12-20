from itertools import product
n=0
ans=0
for s in product('ИМНСУ',repeat=4):
    n+=1
    if sum(c in 'МНС' for c in s)>=sum(c in 'ИУ' for c in s):
        ans=n
print(ans)