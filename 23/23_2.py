def f(x,y,p):
    if x==y: return 1
    if x>y: return 0
    res=0
    if p!='A': res+=f(x+1,y,'A')
    if p!='B': res+=f(x+3,y,'B')
    if p!='C' and '1' in str(x):
        res+=f(int(str(x).replace('1','3')),y,'C')
    return res
print(f(11,94,''))