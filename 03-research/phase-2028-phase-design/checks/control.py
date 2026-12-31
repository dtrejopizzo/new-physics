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
def cosine(j):
    return sum(F((-1)**i,fac(2*i))*absolute_moment(2*i+j) for i in range(12))
a,b=absolute_moment(0),absolute_moment(2)
c,d=cosine(0),cosine(2)
det=7*(b*c-a*d)
pref=F(72,100)*F(15,32)/(2*pi)
print('half-contrast lower approximation in millionths',pref*det*F(173205,100000)*10**6//4)
B=7*b-a
D=7*d-c
p0=F(8,10)*F(67,1000)+pref*(a*a+c*c+F(3,4)*(B*B+D*D))/4
extra=pref*F(173206,100000)*(a*B+c*D)/4
print('ref and additional cosine times 1e6',p0*10**6//1,extra*10**6//1)
assert all(abs(x)<3 for x in (a,b,c,d))
assert B*a+D*c>0 and 0<det<2
l,h=F(173205,100000),F(173206,100000)
assert l*l<3<h*h
for x,y,lo,hi in [(a,B,259,261),(c,D,169,171)]:
    assert y>0
    assert F(lo,1000)+F(1,10**8)<pref*(x+l*y/2)**2<pref*(x+h*y/2)**2<F(hi,1000)-F(1,10**8)
print('endpoint excesses per unit gain in thousandths (259,261), (169,171)')
# Bounds for the ratio optimized direct / fixed bright on endpoint family.
# Relative denominator at t versus midpoint m, t=m+delta*(q-1/2).
# lambda(t)(1-lambda(t)) >= lambda(m)(1-lambda(m))*(1-k*abs(q-1/2)).
# At smaller t k<=delta/lambda(m); at larger t the denominator increases.
Kmax=F(92,214)
assert Kmax< F(43,100)
# FI direct relative to bright fixed is at most (1-b(1-b)/Lmax) times this.
assert F(28,1000)*F(972,1000)/(2*F(28,1000)*F(972,1000)+F(944,1000)*F(261,1000))>F(9,100)
# (1-4x²)/(1-.43x) < 1.013 by negative discriminant
assert (F(1013,1000)*F(43,100))**2 < 16*F(13,1000)
assert F(91,100)*F(1013,1000)<F(93,100)
print('optimized endpoint direct <0.93 times fixed coherent')
for i in range(1,10):
    b0=F(i,100)
    for j in range(1,30):
        t=F(j,100)
        L=2*b0*(1-b0)+(1-2*b0)*t
        V=(b0+t)*(1-b0-t)
        assert L-V==b0*(1-b0)+t*t
        assert (1-b0)/(1-b0-t)+b0/(b0+t)+(1-2*b0)**2/L==(1+t*t/V)/L
print('261 exact identities checked')
