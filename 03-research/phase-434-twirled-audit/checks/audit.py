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
N=50000
H=tau+phase**2+F(1,1000)
err=5*F(22,7)*delay+F(1,1000)
alpha=F(7,1000)
assert 2*N*alpha**2>F(9,2) and 4/F(27,10)**4/F(16,10)<F(1,20)
for R in (64,96,128,192,256):
    L=R-1-delay
    lost=2*(1/L+5/(p*F(4,9)*L**2))/(F(4,9)*p*p)
    delta=C*H+err+lost
    zmax=F(4,7)+F(2,7)*F(278,1000)/3
    width=(alpha+F(2,7)*F(901,1000)*H+err+lost)/(F(2,7)*(1-F(624,1000)/3))
    z=z0-delta
    n=16500
    assert N*z>n and (N*z-n)**2/(2*N*z)>12
    b=up(F(12))*(H*(1+delta/z)+B*(2*err+lost)/z)+up(F(2,3))*delta/z
    risk=(up(96*B*B/n)+b)**2+2/F(27,10)**12
    print(R,*[-(-x*10**6//1) for x in (width,risk)])
    observed=F(2,5)
    lb=observed-alpha
    fixed=up(F(12))*(H*(1+delta/lb)+B*(2*err+lost)/lb)+up(F(2,3))*delta/lb
    station=96*B**2/(observed*N)+fixed**2
    print('iid upper millionths',-(-station*10**6//1))
    if R>=192: assert risk<F(1,8)
    if R==64: assert station<F(104,1000)
# Squared overlaps: different supports share one coordinate;
# equal supports have inner product (1+omega^k)/2.
gram=[[F(1) if i==j else F(1,4) for j in range(9)] for i in range(9)]
for i in range(9):
    assert sum(gram[i])==3
    for j in range(9):
        assert sum(12*(gram[i][k]-F(1,3))*gram[k][j] for k in range(9))/9==gram[i][j]-F(1,3)
print('81 dual frame identities passed')
from math import factorial
assert sum(F(49,10)**k/factorial(k) for k in range(14))>125
