from ipaddress import ip_network
ans=0
for p in range(33):
    n=ip_network(f'142.198.113.106/{p}',0)
    if str(n).split('/')[0]=='142.198.112.0':
        ans=p
print(ans)