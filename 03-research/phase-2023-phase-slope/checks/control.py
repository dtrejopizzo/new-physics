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
def absolute_moment(n):
    return sum(2*c*(F(1,2*i+n+1)-F(1,2*i+n+3)) for i,c in enumerate(K))
def component(j):
    return sum(F((-1)**(n//2),fac(n))*absolute_moment(n+j) for n in range(24) if n%2==0),sum(F((-1)**(n//2),fac(n))*absolute_moment(n+j) for n in range(24) if n%2)
a,b=component(0)
c,d=component(2)
det=7*(a*d-b*c)
pref=F(72,100)*F(15,32)/(2*pi)
print('gain floor units 1e-6',pref*det*F(173205,100000)*10**6//1)
assert all(abs(x)<3 for x in (a,b,c,d))
assert 0<det<2
l,h=F(173205,100000),F(173206,100000)
assert l*l<3<h*h
pad=F(1,10**8)
assert pref*det*l-pad>F(839,10000)
assert pref*det*h+pad<F(841,10000)
G=F(839,10000)
partner=F(72,100)*F(8,10)*F(11,1000)
assert G>12*partner
drift=F(1,100)
assert G-drift>2*partner+drift
assert G*F(3,5)>F(1,20)
threshold=F(4,100)
for name,margin in [('false alarm',threshold-drift),('reference miss',G-drift-threshold),('unknown error',F(3,5)*G-drift)]:
    exponent=4000*margin**2
    assert exponent>dict([('false alarm',3),('reference miss',4),('unknown error',6)])[name]
    print(name,'exponent lower',exponent)
assert sum(F(3**j,fac(j)) for j in range(10))>20
assert sum(F(4**j,fac(j)) for j in range(10))>40
assert F(8,10)*F(9,10)*F(1,200)+F(6,1000)<drift
print('nominal half-contrast strictly between 0.0839 and 0.0841')
