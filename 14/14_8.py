for x in range(2030,0,-1):
    n=6**260+6**160+6**60-x
    k=0
    while n:
        if n%6==0:
            k+=1
        n//=6
    if k==202:
        print(x)
        break