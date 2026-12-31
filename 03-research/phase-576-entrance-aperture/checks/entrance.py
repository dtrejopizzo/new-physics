from fractions import Fraction as F
from math import factorial
K=50000
D=2*10**12
A=10**14
R=2*10**16
r=F(64,7*10**15)
g=F(1,800*2**23)
gap=F(5,10**12)
d=F(1,10**7)
assert (1-d)*(g-F(11,10)*gap)-d/4096>F(16,2**37)
leak=F(2,3*20)*F(40,A*gap)**20
assert D*(F(2*K,32)*r+r*r/64)<64
assert 2*A*r<2 and (1+F(64,K)*r)**64<2
moment=2*3**66*factorial(64)/(R*r)**64
cost=232*F(22,7)
cs=cost*F(10,R)*F(64,K)
eta=moment*cost
assert F(132,1)*F(3,K)<F(12,1000)
assert 2*eta+4*cs+2*leak<F(1,10**10)
assert F(3*10**7+2*10**8,A)+2*leak+eta<F(3,10**6)
assert F(425,10**6)**2+F(31,10**8)<F(5,10**7)
print('radius factor',2*10**20//R)
print('alarm slack rounded up trillionths',1+int((2*eta+4*cs+2*leak)*10**12))
assert F(425,10**6)**2+F(23*10**7,A)**2+F(31,10**8)<F(5,10**7)
