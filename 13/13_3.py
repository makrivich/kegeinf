from ipaddress import ip_network
n=ip_network('98.71.254.171/255.248.0.0',0)
a=list(n)
for ip in a[1:-1]:
    if bin(int(ip)).count('1')%7==0:
        print(str(ip).replace('.',''))
        break