x=17*16**455+2**67-4**47+58
k=0
while x:
    d=x%8
    if d%2==0 and d!=6:
        k+=1
    x//=8
print(k)