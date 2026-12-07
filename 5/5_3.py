res=[]
for n in range(1,1000):
    s=bin(n)[2:]
    if n%5==0:
        s=s+'1'
    else:
        s=s+bin((n%5)*2)[2:]
    r=int(s,2)
    if r>102:
        res.append(r)
print(min(res))