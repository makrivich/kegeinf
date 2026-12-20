n=10+26+450
i=0
while 2**i<n:i+=1
min_b=100*1024//575+1
l=1
while (l*i+7)//8<min_b:l+=1
print(l)