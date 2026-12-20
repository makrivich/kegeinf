from ipaddress import ip_network
n=ip_network('218.194.82.148/255.255.255.192',0)
a=list(n)
print(str(a[-2]).replace('.',''))