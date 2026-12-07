def to_tr(x):
    s=''
    while x>0:
        s=str(x%3)+s
        x//=3
    return s

ans=[]
for n in range(4,200):
    s=to_tr(n)
    if len(s)>=2 and s[-2:]=='10':
        r_str='2'+s
    else:
        r_str='1'+s
    r=int(r_str,3)
    if r>130:
        ans.append((n,r))

print(min(ans))