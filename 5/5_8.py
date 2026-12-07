def to_tr(x):
    s=''
    while x>0:
        s=str(x%3)+s
        x//=3
    return s

ans=[]
for n in range(1,1000):
    s=to_tr(n)
    if n%5==0:
        r_str=s+s[-3:]
    else:
        r_str=s+to_tr((n%5)*5)
    r=int(r_str,3)
    if r<5496:
        ans.append(n)

print(max(ans))