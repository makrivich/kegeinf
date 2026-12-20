from ipaddress import ip_network
n=ip_network('211.46.0.0/255.255.128.0',0)
print(sum(1 for ip in n if bin(int(ip)).count('1')%4==0 and bin(int(ip)).endswith('11')))