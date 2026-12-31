"""Vacuum-row identity, Hermitian discount, trace polynomial and example budgets."""
from fractions import Fraction as F
from itertools import product
h,g=F(8,25),F(4,15)
assert h/4*F(4,9)+h*F(13,18)==g
assert h/4*F(4,9)+h*F(1,36)==g/6
# In coordinates vacuum, u, z. Each branch flag is (u + sign z)/sqrt(2).
# Complex entries are pairs of fractions. Test a Hermitian basis and real/imag multipliers.
for s,v,U,Z,R,I,a,b in product((-1,1),*([(0,1)]*6),(-1,1)):
    # Re[(a+ib) <flag|T lambda|flag>]
    raw=-h*(a*F(v,6)+a*(F(U,3)-F(Z,2)-s*F(R,6))+b*s*F(5*I,6))
    target=-h*a*F(v-Z,2)
    diff=h*(a*F(v-U,3)+s*(a*F(R,6)-b*F(5*I,6)))
    assert raw-target==diff
# 1/(1.3+1.7z)+.7+23z/60 >= 1.35
a,b,c,d=F(13,10),F(17,10),F(23,60),F(65,100)
assert (a*c-b*d)**2<4*b*c*(1-a*d)
assert F(27,40)*g-F(8,45)==F(1,450)
assert 32*h/9<F(107,100)**2 and F(56,5)<F(335,100)**2
assert F(107,100)+F(335,100)+F(128,10)<18
assert (4*2)**2*8*h==F(128,10)**2
D=F(6,10000**2)
ell=F(1,1000**2)
delta=F(4,10001)
W=delta**2*(F(71,25)**2+F(17,2)*delta)/16
assert 18**2*D<F(5,1000)**2 and 16*g*ell<F(3,1000)**2
assert F(16,25)*W<F(1,1000)**2
assert F(1,450)-F(9,1000)**2>F(1,500)
print("vacuum identity, supported skew discount and polynomial OK")
print("four-copy squared budgets",D,ell,delta)
print("mean unnormalized gap above 1/500")
