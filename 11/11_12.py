max_b=170*1024//5100
i=0
while (24*(i+1)+7)//8<=max_b:i+=1
print(2**i-52-10)