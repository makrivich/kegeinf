ans=[]
for n in range(1,100):
    s=bin(n)[2:]
    if n%2==0:
        r_str='10'+s+'10'
    else:
        r_str='1'+s+'00'
    r=int(r_str,2)
    if r>100:
        ans.append((r,n,r_str))

print(min(ans))