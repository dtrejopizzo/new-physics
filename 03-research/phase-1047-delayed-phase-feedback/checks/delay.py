from fractions import Fraction as F
from math import isqrt
c=F(569,1000)
C=F(695,1000)
assert F(665,1000)*F(1044,1000)<C
for blocks in (400,):
    B=80000//blocks-10
    V=F(16,5)/B/c**2
    w=F(4,25)
    for j in range(1,blocks+1):
        a=max(j-1,C/c-j)
        q=V*w
        upper=F(isqrt(q.numerator*10**30//q.denominator)+1,10**15)
        w=(a*a*w+V+(C/c-1)*upper)/j**2
    risk=w+F(32,3*10**9)+F(8,10**15)
    print(blocks,B,int(risk*10**9)+1)
    assert 20000+blocks*(B+10)==100000
    assert risk<F(134,10**6)
