from fractions import Fraction as F
from math import comb
# X and centered Z scores. Pauli commutator has magnitude 2.
v,m4,t=4,16,F(1,2)
assert t*t*max(m4,3*v*v)<=3*v
A=t*v/2
B2=t*t*(16+16)
central=min(A/2,A*A/(4*B2))/2
r=F(1,2)
h2=4*4*F(1+r,2)*F(1-r,2)/(1-r*r)
assert h2==4
assert 1-F(1,2)**2/2>F(1,2)
R=32*(8+F(1,4))+128*(448+F(3,16))
for b in range(1,65):
    walk=sum(abs(2*i-b)*comb(b,i) for i in range(b+1))
    assert 2*walk**2>=b*4**b
print('central max loss lower coefficient',central)
print('polarized max loss lower coefficient',h2/32)
print('polarized even batch upper coefficient',max(4*R,40))
