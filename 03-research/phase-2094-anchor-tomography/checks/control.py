from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
# A=diag(1/4,1/4), remote columns of its Gram factor.
cols=[(F(3,10),F(4,10)),(F(4,10),F(-3,10))]
for j,c in enumerate(cols):
    g=[F(3,5),F(4,5)][j]
    p=sum(v*v for v in c)
    z=[g*v for v in c]
    assert sum(v*v for v in z)==g*g*p and p==F(1,4)
    assert [v/g for v in z]==list(c)
    print("column",j,p,g)
for n in (2,4,8,16,32):
    p=F(1,n*n+1); a=1-p; c=n*p
    assert a*p==c*c and a*p-(c/2)**2==3*a*p/4
    assert F(1,2)*c==1*(c/2)
    print("collision",p,3*p/4,c)
# Pure-state bound with one anchor, d remote modes.
for d in (1,2,4,8):
    m=100000//(1+3*d)
    a=F(1,2);g=F(3,5)
    risk=2*(up(F(d+1,m))+2*up(F(d,2*m)/(a*g*g)))
    print("pure",d,m,m*(1+3*d),int(10**6*risk)+1)
