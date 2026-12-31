from fractions import Fraction as F
from math import isqrt
r=299970
eps=F(1,10**16)
lam=1-eps
# bound log(10) via positive series for 2 atanh(9/11)
x=F(9,11)
v=2*sum(x**k/k for k in range(1,102,2))
assert F(23,10)<v and v+2*x**103/(103*(1-x*x))<F(2303,1000)
def ceil(x):
    return -(-x.numerator//x.denominator)
def root(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
tv=root(r*(1-lam**3))
print('TV and risks in billionths',ceil(tv*10**9),ceil((F(124966,10**6)+2*tv)*10**9),int((F(128372,10**6)-2*tv)*10**9))
assert tv<F(1,10**5)
print('three actions below',ceil(3*r*16*F(2303,1000)))
hs=2*16*F(23,10)-(1-eps**2)
assert hs>72
print('field defect squared per mode above',int(hs))
assert F(4,3)/(1-F(1,10**6))<F(6,5)**2
assert (2*F(22,7)*F(29,9)+F(1,100))*F(6,5)<25
