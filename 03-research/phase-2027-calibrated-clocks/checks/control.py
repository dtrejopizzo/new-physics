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
pad=F(1,10**8)
A=2*(p0-F(8,10)*F(67,1000))
assert F(145,1000)+pad<A<F(146,1000)-pad
assert F(69,1000)+pad<2*extra*l/h<2*extra<F(70,1000)-pad
assert F(19,1000)+pad<pref*det*l/2<pref*det*h/2<F(193,10000)-pad
print('bright increments A,C,S in thousandths (145,146), (69,70), (19,19.3)')
A0,A1=F(145,1000),F(146,1000)
C0,C1=F(69,1000),F(70,1000)
S0,S1=F(19,1000),F(193,10000)
b0,b1=F(28,1000),F(54,1000)
g0=F(9,10)
assert b1+A1+C1+S1<F(29,100)
ratio=1+b0*(1-b0)/(b0*(1-b0)+(1-2*b0)*(A1+C1))
assert ratio>F(111,100)
print('zero-phase ratio lower',ratio)
rmax=F(134,1000)
assert S1/A0<rmax
V=F(216,1000)
assert F(21,100)*(1+rmax**2)+b1*rmax**2<V
d=F(55,100)
margin=g0*S0*(A0*(d*d/2-d**4/24)+C0*(d-d**3/6))/(A1+C1)
exponent=100000*margin**2/(2*(V+(1+rmax)*margin/3))
print('comparison margin above',margin*10**6//1,'millionths, exponent above',exponent*1000//1,'thousandths')
assert exponent>4
assert g0*A0>F(13,100)
assert 100000*F(13,100)**2/2>6
assert sum(F(4**i,fac(i)) for i in range(14))>50
assert sum(F(6**i,fac(i)) for i in range(14))>200
