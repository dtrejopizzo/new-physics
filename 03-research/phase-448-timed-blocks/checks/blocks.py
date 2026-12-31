from fractions import Fraction as F
from math import isqrt
def up(x):
    return -(-x*10**6//1)
def root(x):
    return F(isqrt(x.numerator*10**12//x.denominator)+1,10**6)
beta=F(2,9)
p=F(314,100)
L=F(299)
assert 2*L+F(63,2)<=630
tail=1/(4*p*p*beta**3*L**3*(1-1/(16*beta**2*L**2))**2)
for groups in (1,5,10,15,20,25,30):
    n=5555//groups
    h=F(2,n+1)+F(12,(n+1)*(n+2))+F(3,4)**n
    # round before exponentiation
    h=F(up(h),10**6)
    chi=(1+h)**(2*groups)-1
    leak=3*9*groups*tail
    assert leak<1
    tv=root(chi)+2*(root(leak)+leak)
    risk=max(0,(1-tv)/2)
    print(groups,n,up(leak),up(tv),int(risk*10**6))
    if groups==10: assert risk>F(35,100)
