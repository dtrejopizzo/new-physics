from fractions import Fraction as F
from itertools import product
def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
I=(1,0,0,1)
Z=(1,0,0,-1)
def rot(t):
    c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
    return (c,-s,s,c),c*c-s*s,2*c*s
for t in [F(-1,3),F(1,5),F(0),F(1)]:
    table=[rot(F(1,3)),rot(t)]
    n=0
    for b in product(range(2),repeat=4):
        for e in product(range(2),repeat=4):
            a=d=I
            for j in range(4):
                r=table[b[j]][0]
                a=mul(mul(Z,r) if e[j]^(j>=2) else r,a)
                d=mul(mul(Z,r) if e[j]^(j<2) else r,d)
                v=sum(x*y for x,y in zip(a,d))/2
                if j==1:
                    assert v==table[b[1]][1]
            _,c,s=table[b[1]]
            _,u,z=table[b[3]]
            assert v==c*u+(-1)**(e[1]^e[2])*s*z
            n+=1
    print(t,n)
