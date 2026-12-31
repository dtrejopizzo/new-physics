from fractions import Fraction as F
from math import isqrt
def box(q):
    n=isqrt(q.numerator*10**12//q.denominator)
    assert F(n*n,10**12)<=q<F((n+1)**2,10**12)
    return n,n+1
N=100000
alloc=(33334,33334,33332)
m,n,j=30000,30000,10000
assert sum(alloc)==2*m+n+j==N
for e in (F(2,5),F(9,10)):
    t=e*F(99,200)
    rot=(2/t-1)*sum(F(1,k) for k in alloc)
    pilote=4*(4*F(3,4)*e*(F(2,m)+F(1,n))+F(1,4*j))/t**2
    radius=F(1,5)
    info=t/((1-radius)*(2-t*(1-radius)))
    lower=9/(N*info+F(42,1)/radius**2)
    assert lower<=rot<pilote<F(1,16)
    print(e,box(lower)[0],box(rot)[1],box(pilote)[1])
# Axis errors with deterministic bound .01 times sqrt(3)
for e in (F(2,5),F(9,10)):
    t=e*F(99,200)
    q=3*F(1,100)**2+sum(F(1,k) for k in alloc)/(t*t)
    print("axis",e,box(q)[1])
