from fractions import Fraction as Q
C,l=64,Q(1,15)
assert Q(7,4)**2>15*Q(2,9)**2
assert 8/(2*l*C*C)<=Q(120,C*C)
for i in range(1,1001):
    t=Q(i,1000)
    r=t/(16*C)
    g=r*t/(2*C)
    F=1/(1-r*r)+1
    H=2*g-g*g
    assert g==8*r*r and H>=8*r*r
    assert F<=2+2*r*r and F/4>=H/2
    assert -(1-r*t/C)-g==-(1-g)
    assert g*g<=F-H
    assert F-H*(1-Q(120,C*C))/2<=2-r*r
    assert 1/(2*l*(2-r*r))>Q(15,4)
print('1000 critical allowances; t=1 asymptotic lower',1/(2*l*(2-r*r)))
