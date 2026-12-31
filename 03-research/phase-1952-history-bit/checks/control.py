from fractions import Fraction as Q
from itertools import product
C,l=128,Q(1,15)
assert 4/l==60 and 4*60<=Q(C*C,64)
assert 1/(2*l)>2
n=0
for j,k in product(range(1,41),repeat=2):
    eta,t=Q(j,40),Q(k,40)
    r=eta*t/(32*C)
    g=r*t/(2*C)
    F=1/(1-r*r)+1
    assert eta*g==16*r*r and g*g/2<=r*r
    assert F/4>=2*g*eta and F<=2+2*r*r
    for b in [Q(0),Q(1)]:
        info=F-b*F/4-g*eta*(Q(3,8)-2*b)+g*g/2
        assert info<=2-3*r*r
    assert 1/(2*l*(2-3*r*r))>Q(15,4)
    n+=1
print(n,'quality-angle pairs; unit pair leading lower bound',1/(2*l*(2-3*r*r)))
