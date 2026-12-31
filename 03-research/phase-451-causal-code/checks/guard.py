from fractions import Fraction as F
from math import isqrt
def root(x):
    return F(isqrt(x.numerator*10**18//x.denominator)+1,10**9)
def up(x):
    return -(-x*10**6//1)
beta=F(2,9)
p=F(314,100)
for L in (1200,1800,2100,3600,4000):
    tail=1/(4*p*p*beta**3*L**3*(1-1/(16*beta**2*L**2))**2)
    E=2*tail*(1+F(L,1260))
    delta=root(E)+E
    tv=root(26*delta**2)
    fine=F(124766,10**6)+2*tv
    coarse=F(128572,10**6)-2*tv
    assert E<1 and (F(11,9)+1/(200*p))**2<F(123,100)**2*(1-E)
    assert 9000-2*(L+100)-F(63,2)>0
    print(L,up(tv),up(fine),int(coarse*10**6))
    if L>=1800: assert coarse>fine
