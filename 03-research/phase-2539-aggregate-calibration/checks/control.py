from fractions import Fraction as F
from math import comb
for f in (-1,2,3,4):
    assert len({j*f%257 for j in range(257)})==257
    assert all(2*k*f%257 for k in range(1,257))
e,w,z,g=F(9,10),F(1,6),F(99,100)**2,F(49,50)
u=1-e
p=w*(1+2*u**2+3*u**4)
a=p+w*e**4
b=w*(e**2+e**4)
S=12*b*b*(2-a-2*b)*e**4*(p+w)/(1+e**2)**2
N=(1-2*(1-b)**4+(1-2*b)**4)*2*e**2/(1+e**2)**2
D=2+12*u*u+16*u**4
P=16*w**3*e**8*D*4*w*(1-u*u)
from math import isqrt
def tail(t):
    term=total=F(1)
    for i in range(1,81):
        term*=t/i
        total+=term
    return 1/total
eps=F(1,25000)
for n,classes in [(78128,[(S,2*z*F(99,100)/(6*p+1),49,14),(N,z,-47,9)]),(97660,[(P/2,2*z*F(99,100)/D,49,23),(P/4,2*z*F(99,100)/D,2,32)])]:
    assert n%514==0
    risk=tail(F(20,3))
    for Q,V,f,j in classes:
        assert 2*f%257
        q,R,x=g*Q,g*V,F(j,100)
        c=F(isqrt(120*10**24//(40*n))+1,10**12)
        d=q*R*(x-x**3/6-2*(2 if f==2 else F(1415,1000))*c)-4*eps
        assert d>0
        risk+=4*tail((n//2)*d*d/(4*(q+eps)+8*d/3))
    print(n,80*n,'risk upper ppm',-(-risk*10**6//1))
    assert risk<F(1,20)
