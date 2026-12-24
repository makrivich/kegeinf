for x in range(5555,0,-1):
    n=5**150+5**135-x
    k=0
    while n:
        if n%5==4:
            k+=1
        n//=5
    if k==134:
        print(x)
        break