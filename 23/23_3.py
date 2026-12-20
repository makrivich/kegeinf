def f(x,y,b):
    if x==y: return b==3
    if x>y or b>3: return 0
    if '1' in str(x):
        return f(x+1,y,b)+f(int(str(x).replace('1','3')),y,b+1)
    else:
        return f(x+1,y,b)
print(f(11,94,0))