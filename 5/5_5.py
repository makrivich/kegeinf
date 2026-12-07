ans=[]
for n in range(1,200):
    s=bin(n)[2:]
    if n%2==0:
        r_str='1'+s+'00'
    else:
        r_str='10'+s+'1'
    r=int(r_str,2)
    if r<1000:
        ans.append((n,r))

print(max(ans))