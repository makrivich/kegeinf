def f(x,y,k):
    if x==y: return k==1
    if x<y or k>1: return 0
    if x in (48,61): k+=1
    return f(x-1,y,k)+f(x//2,y,k)+f(x//3,y,k)
print(f(106,6,0))