from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
g=F(615,1000)
# Five independent groups: output scale, bypass and three edges.
def bound(a,b,c):
    assert 2*a+3*b+2*c==100000
    h=F(96,100)*g
    k=h*g
    v=up(4/(a*g**2)+1/(a*h**2)+3/(b*k**2))/2
    def rem(n,h):
        return up(F(3*n+4,n**3))/h**2
    # Taylor inequality |log(max(1/2,1+t))-t| <= 2t^2.
    r=2*rem(a,g)+rem(a,h)+3*rem(b,k)
    e=up(F(2,c)+(v+r)**2)/g
    return v,r,e
for a,b,c in [(9000,19000,12500),(12000,18000,11000),(11000,16000,15000)]:
    v,r,e=bound(a,b,c)
    print(a,b,c,*[int(z*10**6)+1 for z in (v,r,e)],int(e*e*10**6)+1)
for i in range(1,10):
    d=F(i,10)
    for j in range(1,10):
        u,v,w=F(j,10),F(10-j,10),F(1,2)
        r=F(97,100)*d
        assert d*d*(r*u*v)*(r*u*w)/(r*v*w*r)==(d*u)**2
print('81 gain identities')
