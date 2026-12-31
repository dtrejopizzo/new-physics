from fractions import Fraction as F
from math import factorial
A=5*10**14
b=F(7,10**12)
tau=10**6
K=50000
R=2*10**16
pi=F(22,7)
r=F(64,7*10**15)
d=F(1,10**7)
assert (1-d)*(F(1,800*2**23)-F(11,10)*b)-d/4096>F(16,2**37)
leak=512*3**5*factorial(19)*(40/(A*b))**19
assert 2*A*r<10
assert (2*10**12+tau)*(F(2*K,32)*r+r*r/64)<64
assert (1+F(64,K)*r)**64<2
pulse=232*pi
eta=pi/2*pulse*2*3**74*factorial(64)/(R*r)**64
cs=pulse*F(10,R)*F(64,K)
slack=4*cs+2*eta+2*leak
print('guard leak trillionths upper',int(leak*10**12)+1)
print('soundness slack trillionths upper',int(slack*10**12)+1)
assert slack<F(1,10**10)
clean=pi/2*F(23*10**7+2*tau,A)
assert 2*clean+eta<F(2,10**6)
assert F(424,10**6)**2+clean**2+F(31,10**8)<F(5,10**7)
