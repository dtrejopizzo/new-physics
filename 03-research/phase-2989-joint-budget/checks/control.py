from fractions import Fraction as Q
from math import factorial
pi=Q(22,7)
tau=Q(1,10**5)
theta=pi+Q(18,100)
assert 2*theta/tau<665000 and 2*pi*theta/tau**2<209000000000
assert pi/tau<315000 and pi**2/tau**2<10**11
s=Q(997,1000)*Q(98,100)**3*Q(707,1000)/2
g=s*Q(573,1000)**2
assert g>Q(108,1000)
n,m=55000,45000
def bound(g):
    x=m*g*g/64
    tail=4/sum(x**j/factorial(j) for j in range(21))
    return (Q(2,n)+Q(2,m))/(3*g/4)**2+tail
assert bound(g)<Q(14,1000)
assert bound(Q(997,1000)*Q(98,100)*Q(707,1000)/2)<Q(13,10000)
rho=Q(45,10**6)+2*Q(521,100000)+Q(545,1000)*Q(1,100)+4*Q(545,1000)/100+Q(7,1000)
assert rho<Q(45,1000)
risk=1-100000*rho**4
assert risk>Q(59,100)
print('overlap upper',rho,'signal risk lower',risk,'joint risk < .014')
print('peak < 665000 slew < 209000000000 latency',7+2*tau)
w=Q(2,5)
a=1-2*w*(1-(pi*w)**2/36)
assert Q(1,5)<a<Q(236,1000)
# squared visibility of one sharp leading factor
r2=a*a+(1-a*a)*Q(9,100)**2
assert r2<Q(252,1000)**2
full=Q(252,1000)+Q(24,1000)+Q(7,1000)
assert n*g*g>100000*full**4
print('full box center information ratio >',int(1000*Q(n,100000)*g*g/full**4),'/1000')
assert n*g*g>1500*100000*rho**4
