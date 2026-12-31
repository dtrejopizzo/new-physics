from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
# exp(3/20) <= 1/(1-3/20)
e=F(2,5)
t=e/(1-F(3,20))
P=up(t/(1-t)*F(8,3))
S=P*(F(22,7)+F(1,40))+P**3/2
assert P<F(31,20) and S<7
print("peak and slew ceilings in thousandths",1+int(P*1000),1+int(S*1000))
# Composite exchange identity for real fixtures with nonzero leakage
for g in [F(1,2),F(3,4),F(1)]:
    for z0 in [F(-1,3),F(0),F(1,3)]:
        a,d,z,r,b,x=F(3,5),F(4,5),F(-1,4),F(1,2),F(1,8),F(1,6)
        H=g*x*((1-r)*a+r*z0)
        U=g*x*r*d*z
        T=x*b*z
        V=g*b*d
        T0=x*b*z0
        assert U*V==g*g*r*d*d*T
        assert H*V-g*g*r*d*T0==g*g*b*d*x*(1-r)*a
        assert (H/g-r*g*d*T0/V)/((1-r)*a)==x
print("nine calibration cases")
m=100000//10
for eff in (F(1),F(3,5),e,F(1,5)):
    q=F(1,2)
    # Complex RMS for the signed tag, bounded by coincidence variance
    u=1/(100*eff*q)
    assert u*u*m*eff**2*q**2==1
    print("capture",eff,"tag RMS millionths",-((-u*10**6)//1))
