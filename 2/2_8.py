print('w x y z')
for w in range(2):
    for x in range(2):
        for y in range(2):
            for z in range(2):
                f=((w<=z)==(x<=(not y))) and (x or z)
                if f==1:
                    print(w,x,y,z)