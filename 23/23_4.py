def f(x,y):
    if x==y: return 1
    if x>y: return 0
    return f(x+1,y)+f(x+bin(x).count('1'),y)
print(f(5,40))