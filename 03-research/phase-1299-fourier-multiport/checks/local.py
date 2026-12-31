from fractions import Fraction as F
from math import factorial
from itertools import combinations, permutations
for n in (6,8):
    full=set(range(n))
    for x in combinations(range(n),n//2):
        B=full-set(x)
        if n==6:
            assert any({(a+b*i)%6 for i in x}==B for a in full for b in (1,-1))
        else:
            assert any({a^i for i in x}==B for a in full)
    print(n,'modes',len(list(combinations(full,n//2)))//2,'pairs')
def det(x,y):
    a=[0]*4
    for p in permutations(x):
        j=sum(u*v for u,v in zip(y,p))%8
        a[j%4]+=(-1)**(j//4+sum(u>v for i,u in enumerate(p) for v in p[i+1:]))
    return a
x=(0,1,2,5)
assert det(x,x)==[0,8,0,8] and det((3,4,6,7),x)==[0]*4
v=F(2400*85,100*25*8)
assert F(80,1)/sum(v**j/factorial(j) for j in range(45))<F(3,1000)
assert F(6,70000)+6*F(8,10000)<F(5,1000)
print('cyclic eight fails, six-mode simultaneous tail < .003')
