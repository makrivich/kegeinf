def f(x,y):
    if x==y: return 1
    if x>y: return 0
    s=str(x)
    if s[-2]<s[-1]:
        return f(x+1,y)+f(int(s[:-2]+s[-1]+s[-2]),y)
    else:
        return f(x+1,y)
print(f(10,141))