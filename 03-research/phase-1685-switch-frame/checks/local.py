from fractions import Fraction as F
from itertools import product
def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
I=(1,0,0,1)
J=(0,-1,1,0)
Z=(1,0,0,-1)
for t in map(F,['0','1/5','1/3']):
    c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
    A=(c,-s,s,c)
    n=0
    for b in product(range(2),repeat=4):
        for e in product(range(2),repeat=4):
            a=d=I
            for j in range(4):
                r=mul(J,A) if b[j] else A
                a=mul(mul(Z,r) if e[j]^(j>=2) else r,a)
                d=mul(mul(Z,r) if e[j]^(j<2) else r,d)
            v=sum(x*y for x,y in zip(a,d))/2
            assert v==(-1)**(b[1]^b[3])*(1-2*(2*c*s)**2*(e[1]^e[2]))
            n+=1
    print(t,n)
