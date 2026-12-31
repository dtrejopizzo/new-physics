from fractions import Fraction as F
from math import isqrt
U=10**12
pi=F(22,7)
T=F(0)
for j in range(1,6):
    d=2*sum(F(1,r)-F(isqrt(U**2//(1+r*r)),U) for r in range(1,j+1))
    low=d-F(2*j,U)
    assert low>F('.58') and d<1
    T+=pi*F('1.733')/low
    print(j,low,d)
assert T+pi/2<42
ramp=F('.0005')
orb=15*F('.004')**2/2
first=pi/2*orb+ramp/2
tail=T*orb+5*ramp/2
err=first+tail**2+F('.0005')
L=1-F('.91')**6
N=50000
var=1/((N+1)*L)+3/((N+1)*(N+2)*L**2)
assert (1-L)**50<F(1,10**10)
risk=2*(var+4*err**2+F(1,10**10))
a=F(1,5)
prior=2*pi*pi/a**2
def bound(factor):
    return 4/(factor*2*N*F('.094')/(1-2*a*a)+prior)
print('time, first, tail, bias, risk, collective, separate')
for x in [T+pi/2,first,tail,2*err,risk,bound(2),bound(1)]:
    print(x*10**9//1,'to',x*10**9//1+1,'in billionths')
assert risk<F('.000102') and bound(2)>F('.00019') and bound(1)>F('.00037')
