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
assert pref*det*l/4-pad>F(95,10000)
assert pref*det*h/4+pad<F(96,10000)
assert p0+pad<F(1264,10000)
assert p0+extra+pad<F(162,1000)
assert F(72,100)*F(8,10)*F(11,1000)*2>F(96,10000)
assert F(72,100)*F(8,10)*F(106,10000)*2>F(96,10000)
eps=F(5,10000)
thr=F(49,10000)
g=F(95,10000)
def bern(n,t,p):
    return n*t*t/(2*(p*(1-p)+t/3))
bounds=[bern(56000,thr-eps,F(141,1000)),2*56000*(F(14,100)-eps-F(134,1000))**2,bern(56000,g-thr-eps,F(127,1000)),2*56000*(F(134,1000)-F(127,1000))**2,bern(44000,F(3,5)*g-eps,F(163,1000))]
for x in bounds:
    print('exponent lower',x*1000//1,'/1000')
assert min(bounds[:2])>3
assert min(bounds[2:])>4
assert sum(F(3**j,fac(j)) for j in range(10))>20
assert sum(F(4**j,fac(j)) for j in range(15))>54
assert F(5,12)+F(1,2)<1
assert F(72,100)*F(6,10000)<eps
print('all sign, reference and phase margins passed')
