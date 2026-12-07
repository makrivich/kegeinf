ans=[]
for n in range(1,100):
    s=bin(n)[2:]
    if n%2==0:
        r_str=s+s[-2:]
    else:
        r_str='1'+s+'1'
    r=int(r_str,2)
    if r>100:
        ans.append(n)

print(min(ans))