from ipaddress import ip_network
k=0
for p in range(33):
    n=ip_network(f'76.155.48.2/{p}',0)
    if str(n).split('/')[0]=='76.155.48.0':
        k+=1
print(k)