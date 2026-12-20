from itertools import product
k=0
for s in product('012345',repeat=6):
    if s[0]!='0' and s.count('2')==1:
        w=''.join(s).replace('1','N').replace('3','N').replace('5','N')
        if 'N2' not in w and '2N' not in w:
            k+=1
print(k)