from ipaddress import ip_network
n=ip_network('112.160.0.0/255.240.0.0',0)
print(sum(1 for ip in n if bin(int(ip)).count('1')%5==0))