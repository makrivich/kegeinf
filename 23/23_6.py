def f(x,y):
    if x==y: return 1
    if x>y: return 0
    s=str(x)
    if s[0]<s[-1]:
        return f(x+1,y)+f(int(s[-1]+s[1:-1]+s[0]),y)
    else:
        return f(x+1,y)
print(f(102,300))