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
m=24000
def tail(t):
    term=total=F(1)
    for j in range(1,81):
        term*=t/j
        total+=term
    return 1/total
risk=0
A=g*S*g*2*z*F(99,100)/(6*p+1)
B=g*N*g*z
for q,M,x,y in [(g*S,A,F(29,100),F(35,10000)),(g*N,B,F(15,100),F(10,10000))]:
    assert 4*eps<F(866,1000)*M*(y-y**3/6)
    t=F(866,1000)*M*(x-x**3/6)/2-2*eps
    assert t>0
    risk+=12*tail(m*t*t/(2*(q+eps)+4*t/3))
    print('radius',x,'population radius',y)
print('joint ppm upper',-(-risk*10**6//1))
assert risk<F(1,20)
for M,q,V in [(A,g*N,B),(B,g*S,A)]:
    assert eps*V/(q*M)<1
    print('alias radius microradians floor',int(10**6*eps*V/(q*M)))
