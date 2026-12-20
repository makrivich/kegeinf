max_b=150*1024//1200
i=0
while (80*(i+1)+7)//8<=max_b:i+=1
print(2**i)