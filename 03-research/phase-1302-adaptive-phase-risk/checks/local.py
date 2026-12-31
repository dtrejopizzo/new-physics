from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(110))
risk=F(0)
for n,d,a in [(75000,F(285,10000),F(40,100)),(25000,F(95,1000),F(24,100))]:
    mean=F(2,10)/(n*d*d)
    peak=F(29,100)/(n*d*d)
    H=1+2/d
    K=(3-2*a)/(1-a)**2
    risk+=mean*(1+F(2,n)+K*(peak+H**2/n**2))+4*tail(a*a/(2*(peak+H*a/(3*n))))
floor=1/(1+100000*F(1,4)*F(3,10)**2/10)
assert floor==F(1,226)
assert risk<F(428,100000)<floor*(1-F(32,1000))
print('average risk upper, millionths rounded up:',risk*1000000//1+1,'adaptive floor:',floor)
vs=F(29,100)/(75000*F(285,10000)**2)
vc=F(2,10)/(25000*F(95,1000)**2)
assert risk+32*vs*vc<F(442,100000)<floor
assert risk+8*vs*vc<F(431,100000)<floor*F(975,1000)
print('five-phase risk upper, millionths rounded up:',(risk+8*vs*vc)*1000000//1+1)
