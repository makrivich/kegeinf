lo=51*1024**2
hi=52*1024**2
k=0
for n in range(1,10000):
    i=0
    while 2**i<n:i+=1
    b=(312*i+7)//8
    if lo<b*125700<hi:k+=1
print(k)