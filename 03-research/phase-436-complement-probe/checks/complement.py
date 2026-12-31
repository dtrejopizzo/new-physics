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
H=F(21,1000)
n=1700
N=5555
def risk(R,leak):
    L=R-1-delay
    lost=2*(1/L+5/(p*F(4,9)*L**2))/(F(4,9)*p*p)
    e=error+leak
    delta=C*H+e+lost
    z=z0-delta
    assert N*z>n and (N*z-n)**2/(2*N*z)>12
    # Bound |X/b| by 4/9.
    t=F(4,9)
    optical=(H-phase**2/2)*(F(4,3)+t/3)+phase**2*t/2
    bias=optical*(1+delta/z)+(F(8,3)*B*e+(F(4,3)*B+F(2,3))*lost)/z
    var=F(9,4)*B**2*(1+delta/z)+(2*B+F(2,3))**2*(C*H+e)/z
    return z,12*bias*bias+F(96,9)*var/n+18/F(27,10)**12
for R in (64,96,128,160,192,256,512,1024):
    z,r=risk(R,F(0))
    print(R,z*10**6//1,-(-r*10**6//1))
assert 1/(F(854,1000)*F(624,1000))-F(1,3)>F(3,2)
assert 1/(F(854,1000)*F(901,1000))+F(1,3)>F(3,2)
for R in (128,192,256):
    for eta in (0,1,2,3):
        z,r=risk(R,F(eta,2000))
        print('R',R,'difference per mille',eta,'risk upper millionths',-(-r*10**6//1))
assert risk(160,0)[1]<F(1,8)
assert risk(256,F(1,2000))[1]<F(1,8)
u=F(82,122)
w=100*(F(81,100)/(F(2,3)-F(1,4000))+F(18,100)*u)
assert 7*u+21*w<3000
assert F(9000000+6)+F(6*9000000,4000**2)<10000000
assert F(10000000,20000**2)==F(1,40)
for g in (F(-3,4),F(1,2)):
    b=F(1,3)-1/g
    for f in (F(0),F(1,3),F(1)):
        p=(1-g*f)/(3-g)
        x=f-F(1,3)
        assert b*(3*p-1)==x
        assert p*(2*b-x)**2+(1-p)*(-b-x)**2==2*b*b+b*x-x*x
print('conditional identities and rare intervention constants passed')
