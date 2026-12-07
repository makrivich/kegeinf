print('w x y z')
for w in range(2):
    for x in range(2):
        for y in range(2):
            for z in range(2):
                f=((x or y)<=z) or (y==w) or z
                if f==0:
                    print(w,x,y,z)