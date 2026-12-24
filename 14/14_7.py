for x in range(1,600):
    n=125**200-5**x+74
    k=0
    while n:
        if n%5==4:
            k+=1
        n//=5
    if k==100:
        print(x)
        break