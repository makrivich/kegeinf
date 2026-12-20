for s in open('9.txt'):
    a=sorted([int(x) for x in s.split()])
    if len(set(a))==5:
        if 2*(a[0]+a[4])>a[1]+a[2]+a[3]:
            print(sum(a))
            break