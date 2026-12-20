n=10+1234
i=0
while 2**i<n:i+=1
max_b=2050*1024//65536
l=0
while ((l+1)*i+7)//8<=max_b:l+=1
print(l)