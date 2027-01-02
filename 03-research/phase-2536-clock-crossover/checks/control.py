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
def bounds(q,r):
    r*=g
    m=lambda i:F(comb(2*i,i),4**i)
    lo=sum(r**(2*k+2)*(m(k)-m(k+1)) for k in range(256))
    return (2*q*g*lo,2*q*g*(lo+r**512))
def show(name,L,H):
    print(name,int(L*10**6),-((-H.numerator*10**6)//H.denominator))
A=bounds(S,2*z*F(99,100)/(6*p+1))
B=bounds(N,z)
C=bounds(P,2*z*F(99,100)/D)
for name,interval in [('parity mean',A),('parity contrast',B),('Walsh mean',C),('Walsh contrast',[x/2 for x in C])]:
    show(name,*interval)
for name,X,f in [('mean',A,1),('contrast',B,2),('contrast linked',B,1)]:
    L,H=f*X[0]/C[1],f*X[1]/C[0]
    show(name+' crossover',L,H)
    for r in (F(5,4),F(2)):
        show(name+' ratio at '+str(r),L/r,H/r)
assert 192*514==98688 and 192*514<100000
def tail(t):
    x=s=F(1)
    for j in range(1,81):
        x*=t/j
        s+=x
    return 1/s
assert 190*514==97660 and 152*514==78128 and 95*514==48830
for kind,settings in [('parity',[(S,2*z*F(99,100)/(6*p+1),F(11,100)),(N,z,F(6,100))]),('Walsh',[(P/2,2*z*F(99,100)/D,F(18,100)),(P/4,2*z*F(99,100)/D,F(25,100))])]:
    n=39064 if kind=='parity' else 48830
    fail=0
    for q,v,x in settings:
        d=q*g*g*v*(x-x**3/6)
        fail+=4*tail(n*d*d/(4*q*g+8*d/3))
    print(kind,"failure upper millionths",1+int(fail*10**6))
    assert fail<F(1,20)
