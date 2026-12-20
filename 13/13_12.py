from ipaddress import ip_network
ans=0
for p in range(33):
    n=ip_network(f'111.233.75.16/{p}',0)
    if str(n).split('/')[0]=='111.233.75.0':
        ans=len(list(n))
print(ans)