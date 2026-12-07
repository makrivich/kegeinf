ans=[]
for n in range(1,200):
    s=bin(n)[2:]
    if n%3==0:
        r_str=s+'010'
    else:
        r_str=s+bin((n%3)*5)[2:]
    r=int(r_str,2)
    if r>300 and r%2==0:
        ans.append((r,n))

print(min(ans)[1])