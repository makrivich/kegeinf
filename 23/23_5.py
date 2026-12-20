def f(x,y):
    if x==y: return 1
    if x>y: return 0
    s=str(x)
    z=int(s[-1]+s[:-1])
    if z>x:
        return f(x+1,y)+f(z,y)
    else:
        return f(x+1,y)
print(f(102,500))