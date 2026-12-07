ans=[]
for n in range(1,100):
    s=bin(n)[2:]
    if n%2==0:
        r_str='10'+s
    else:
        r_str='1'+s+'01'
    r=int(r_str,2)
    if r<30:
        ans.append(n)

print(max(ans))