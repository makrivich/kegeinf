from ipaddress import ip_network
n=ip_network('192.168.12.207/255.192.0.0',0)
a=list(n)
for ip in reversed(a[1:-1]):
    if f'{int(ip):032b}'.count('1')==16:
        print(str(ip).replace('.',''))
        break