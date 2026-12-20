from ipaddress import ip_network
n=ip_network('102.162.200.51/255.255.255.0',0)
a=list(n)
print(sum(int(x) for x in str(a[-2]).split('.')))