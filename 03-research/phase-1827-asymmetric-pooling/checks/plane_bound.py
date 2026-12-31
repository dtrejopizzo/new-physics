"""Global designated-pair trace bounds, rational interval arithmetic."""
from fractions import Fraction as F
from math import isqrt
p=F(2,5)
q=1-p
L=F(35,64)
D=F(5,8)
c=[0]*16
e=[0]*16
for v in range(6,16):
    for g in range(2,16):
        c[(v+g)%16]+=(-1)**g-(-1)**v
        e[(v+g)%16]+=(-1)**g+(-1)**v
assert not any(c)
assert sum(x*x for x in e)/(4*L*16**3)==F(1,1120)<F(3,100)**2
def b(t):return 1/(1+2*t/3)
def a(t):return 2*p*q*(1/(1-t)+1/(1-4*t/9)+b(t)/12)
assert a(F(0))==b(F(0))==1
def bound(lo,hi):
    diff=a(hi)-b(hi)
    same=b(lo)+diff*(1-lo/(2*D))**2
    root=F(isqrt(lo.numerator*10**12//lo.denominator),10**6)
    C=F(5,6)-max(0,root-F(3,100))**2/(3*D)
    mixed=b(lo)*(1-C/5)+diff*C*C
    return same,mixed
n=1024
same,mixed=map(max,zip(*(bound(D*i/n,D*(i+1)/n) for i in range(n))))
assert same<F(109,100) and mixed<1
upper=L*(4*p*p*F(109,100)+4*p*q)
lower=F(118861214,129833825)
assert lower>upper
print('intervals',n,'equal upper',same,'mixed endpoint upper',mixed)
print('A upper',upper,'B feasible',lower,'gap',lower-upper)
d=F(1,4480)
improvement=(3*a(d)+b(d))/4
assert improvement>1
print('equal branch relative to parallel',improvement)
