from fractions import Fraction as F
from math import comb
N=100000
L=95000
def accept(k,h):
    return F(sum(comb(k,j)*comb(N-k,5000-j) for j in range(h+1)),comb(N,5000))
false=accept(976,17)
reject=2*(1-accept(90,17))
assert false<F(714,10**10) and reject<F(9,10**7)
p=F(989,1000)
c=F(978,1000)
s=F(51,400)
m=F(15,100)
H=m*m+s/25
old=(H*F(2,1000)/c**2+2*m*m*F(1415,10**6)/p**3)*N/L+m*m/(L-1)/p**2
extra=old/80+(H*50/c**2+2*m*m*25/p**3)/L
risk=F(359,100)+N*(2*old*extra+extra**2)/s**2
service=F(999,1000)
upper=(risk+250000*false)/service
lower=F(3692,1000)*(1-F(2064,1988)*(1-service))**2
print('thousandths: risk and conditional ceilings, lower floor',int(1000*risk)+1,int(1000*upper)+1,int(1000*lower))
assert F(81,80)**2>F(1025,1000)
assert F(22,7)**2/4+F(8,100)**2<F(5,2)
assert upper<F(3684,1000)<lower
