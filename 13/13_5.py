from ipaddress import ip_network
n=ip_network('10.22.44.0/255.255.252.0',0)
a=list(n)
print(sum(1 for ip in a[1:-1] if bin(int(ip)).count('1')%2==0))