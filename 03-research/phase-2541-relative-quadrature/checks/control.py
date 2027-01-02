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
eps=F(1,25000)
m=24415
risk=0
for q,R,x in [(g*S,g*2*z*F(99,100)/(6*p+1),F(14,100)),(g*N,g*z,F(9,100))]:
    d=q*R*(x-x**3/6-F(1,50))-3*eps
    assert d>0
    t=m*d*d/(2*(q+eps)+4*d/3)
    term=total=F(1)
    for j in range(1,81):
        term*=t/j
        total+=term
    risk+=4/total
    print('hit ppm floor',int(q*10**6),'tail exponent floor x100',int(t*100))
print('joint ppm upper',-(-risk*10**6//1))
assert risk<F(1,20)
