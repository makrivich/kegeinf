m=[]
for n in range(1, 300):
  b=f'{n:b}'
  if n%2==0:
    b='10'+b+'0'
  else:
    b='1'+b+'10'
  if int(b,2)>320:
    m.append(int(b,2))
print(min(m))