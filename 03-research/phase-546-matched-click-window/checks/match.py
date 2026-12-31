from fractions import Fraction as F
from math import factorial as fac, ceil
cs,cr=F(99999,100000),F(997,1000)
for c,z,plate,u in [(cs,F(13,100),F(7,100),F(1,16)),(cr,F(443,100),F(437,100),4)]:
    assert (32-plate)**2<64*(16-u) and (32+plate)**2>64*(16+u)
    assert (z/(64-z))**2<1-c*c
assert 4*(1-cs**2*cr**2) < F(25,1000)
loss=1-cs**4*cr**4
assert loss+F(7,1000)<F(2,100)
tau=10**6
N=6
D=tau//2
assert F(27,32)*tau-2>D
assert 2*tau-F(37,32)*tau>D
P=sum(F(fac(N+j),2**j*fac(j)*fac(N-j))*3*200**(N-j)*F(1,16)**j for j in range(N+1))
tail=2*P*(F(1,D)**N+F(16,3*(N-1)*D**(N-1)))
assert 2*tail<F(1,10**12)
T=10**14
pi=F(22,7)
w=F(1,8388608)
assert tau+4096+2*1572858*32*pi+2*10**9+pi*256*4096+pi/w+1 < 3*10**9
b=F(4,10**8)
total=F(2329,10**9)+2*b*(pi/2)+8*b+8*(F(1,10**12)+F(1,10**18))+4*F(3*10**9,T)**2
print('degree upper',ceil(2*tau*F(16,3)))
print('filter error upper e-15',ceil(2*tail*10**15))
print('four-rail loss upper ppm',ceil(loss*10**6))
print('event cost upper ppb',ceil(total*10**9))
assert total<F(4,10**6)
e=24*b
A=(1-F(1,2*10**6))**4
H=F(71,100)*(A-e)**2
dist=2*e/(A-e)+F(29,10**8)/H
assert H>F(7,10) and dist<F(2329,10**9)
