s=0
n=10+s
i=0
while 2**i<n:i+=1
min_b=31*1024**2//7564230+1
l=1
while (l*i+7)//8<min_b:l+=1
print(l)