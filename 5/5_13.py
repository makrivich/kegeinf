ans=[]
for n in range(1,100):
    s=bin(n)[2:]
    if n%3==0:
        r_str=s+s[-3:]
    else:
        r_str=s+bin((n%3)*3)[2:]
    r=int(r_str,2)
    ans.append((abs(130-r),-n,n,r))

print(min(ans)[2])