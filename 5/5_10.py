ans=[]
for n in range(28,200):
    s=bin(n)[2:]
    if sum(map(int,s))%2==0:
        s=s+'0'
        r_str='10'+s[2:]
    else:
        s=s+'1'
        r_str='11'+s[2:]
    r=int(r_str,2)
    ans.append((r,n,r_str))

print(min(ans))