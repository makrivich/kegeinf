def to_tr(x):
    s=''
    while x>0:
        s=str(x%3)+s
        x//=3
    return s

ans=[]
for n in range(1,200):
    s=to_tr(n)
    if n%5!=0:
        r_str=(s[-1]+s[:-1])+to_tr(n%5)
    else:
        r_str=s+s[-1]*2
    r=int(r_str,3)
    if r>123:
        ans.append((r,n,r_str))

print(min(ans))