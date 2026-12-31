from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
def cubic(c):
    return 8*c**3+4*c*c-4*c-1
for x in (-901,-223,623):
    assert cubic(F(x,1000))*cubic(F(x+1,1000))<0
G=F(853,1000)
assert (4*G-2)**2<2
B=max(1/(G*F(623,1000))-F(1,3),1/(G*F(900,1000))+F(1,3))
D=F(2,7)*F(901-624,1000)
z0=F(16,25)*(F(4,7)+G*D/3)
C=F(2,7)*(F(624+901,1000))
p=F(314,100)
phase=F(1,10)
tau=F(1,100)
delay=F(1,10000)
error=5*F(22,7)*delay+F(1,1000)
def risk(R,n=16500):
    L=R-1-delay
    lost=2*(1/L+5/(p*F(4,9)*L**2))/(F(4,9)*p*p)
    h=tau+phase**2
    zerr=C*h+error+lost
    z=z0-zerr
    mu=50000*z
    assert mu>n and (mu-n)**2/(2*mu)>12
    bias=up(F(12))*(h*(1+zerr/z)+B*(2*error+lost)/z)+up(F(2,3))*zerr/z
    return z,96*B**2/n+bias**2+2/F(27,10)**12
for R in (24,32,40,48,64,96,128):
    z,b=risk(R)
    print(R,z*10**6//1,-(-b*10**6//1))
assert risk(64)[1]<F(116,1000)
# Exact conditional identity for arbitrary signed rational contrast surrogates.
for g in (F(1,2),F(-3,4)):
    for w in (F(16,25),F(37,50),F(1)):
        for f in (F(0),F(1,3),F(1)):
            assert w*(F(1,3)-1/g)*((1-g*f)-(1-g/3))==w*(1-g/3)*(f-F(1,3))
print('18 centered response identities passed')
