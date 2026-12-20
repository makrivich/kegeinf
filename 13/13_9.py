from ipaddress import ip_network
ans=0
for m in [255,254,252,248,240,224,192,128,0]:
    n=ip_network(f'154.201.208.17/255.255.{m}.0',0)
    if str(n).split('/')[0]=='154.201.192.0':
        ans=m
print(ans)