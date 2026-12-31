from fractions import Fraction as F
from math import factorial as fac, comb
pi=F(3141592653589793,10**15)
def atan(q,n):
    return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
assert pi<16*atan(5,16)-4*atan(239,5)<16*atan(5,15)-4*atan(239,6)<pi+F(1,10**15)
# K=integral e(t)cos(xt)dt, keeping 12 terms of each factor.
def mom(j):
    return F(2,j+1) if j%2==0 else F(0)
K=[(-1)**i*sum((-1)**j*(pi/2)**(2*j)*mom(2*i+2*j)/fac(2*j) for j in range(12))/fac(2*i) for i in range(12)]
err=2*(F(1,2*10**15)+F(8,5)**24/fac(24)+F(2,fac(24)))
assert err<F(1,10**13)
assert F(4**36,fac(36))<F(1,10**10)
def X(n):
    return sum(c*(mom(2*i+n)-mom(2*i+n+2)) for i,c in enumerate(K))
def V(n):
    return sum(c*(mom(2*i+n)-mom(2*i+n+2))/4**i for i,c in enumerate(K))
def Y(n,h):
    return sum(comb(n,j)*3**(n-j)*V(j+h) for j in range(n+1))/2**(n+1)
terms=[(F((-1)**i,fac(2*i)),X(2*i),7*X(2*i+2)-X(2*i),Y(4*i,0),Y(4*i,1)) for i in range(18)]
A,B,C,D=[sum(t[0]*t[i]*t[j] for t in terms)/(2*pi) for i,j in [(1,3),(2,3),(1,4),(2,4)]]
for x in A,B,C,D:
    n=x*10**8//1
    print('central floor in 1e-8 units',n)
    assert abs(x)<1
norm=F(32,15)*F(16,15)
mean=(A*A+F(3,4)*B*B+7*C*C+F(21,4)*D*D)/norm
cross=(B*C-A*D)/norm
assert F(45825,10000)**2<21<F(45826,10000)**2
assert 0<cross and mean+F(1,10**6)<F(13,1000)
assert F(45825,10000)*cross-F(1,10**6)>F(106,10000)
assert F(45826,10000)*cross+F(1,10**6)<F(11,1000)
print('ideal signed contrast in (0.0106,0.011), reference mean <0.013')
eta2=F(16,25)
gain=eta2*F(9,10)*F(106,10000)
assert gain>F(61,10000)
assert F(22,7)**2/(4*30**2)<F(28,10000)
assert F(22,7)**2/(4*F(63,2)**2)<F(25,10000)
assert F(28,10000)+F(1,10)*F(64,100)<F(67,1000)
for mult,cap in [(1,F(23,1000)),(2,F(31,1000))]:
    avg=eta2*(F(67,1000)*F(25,10000)+F(67,1000)*F(32,100)+F(25,10000)*F(9,10)*F(64,100)+F(9,10)*mult*F(13,1000))
    assert avg<cap
threshold=F(44,10000)
def exponent(n,t,v):
    return n*t*t/(2*(v+t/3))
for a in [2*80000*threshold**2,exponent(80000,gain-threshold,F(23,1000)),exponent(20000,gain*F(3,5),F(31,1000))]:
    assert a>3
    print('exponent lower',a)
assert sum(F(3**j,fac(j)) for j in range(10))>20
assert -F(32,3)+F(56,5)==F(8,15)
assert 2*(F(256,3)-F(896,5)+F(784,7))*F(45,64)==F(51,2)
assert exponent(80000,gain-threshold,F(23,1000))>4
assert exponent(20000,gain*F(3,5),F(31,1000))>4
print('derivative and combined miss margins passed')
