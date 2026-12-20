def f(x,y):
    if x==y: return 1
    if x>y: return 0
    if '1' in str(x):
        return f(x+1,y)+f(int(str(x).replace('1','3')),y)
    else:
        return f(x+1,y)
print(f(10,84))