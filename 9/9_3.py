n=0
ans=0
for s in open('9.txt'):
    n+=1
    a=sorted([int(x) for x in s.split()])
    if len(set(a))==6:
        if 2*(a[0]+a[1]+a[2])<a[3]+a[4]+a[5]:
            ans=n
print(ans)