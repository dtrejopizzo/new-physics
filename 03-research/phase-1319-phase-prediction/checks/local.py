from fractions import Fraction as F
from math import factorial
m=10
N=2*m+1
assert len({j%N for j in range(-m,m+1)})==N
r=F('.3')
assert r/4==F('.075')
gain=(1-F('.000377'))**6-F('.00328')-F('.004')
assert gain>F('.99')
assert r*gain/2-2*F(49,10**9)>F('.1484')
assert 96000*(1+2*F('.0135')+F('.00347')+F('.0034'))<100000
for gap in [F('.112')-r/4,F('.1484')-F('.112')]:
    z=24000*gap**2/2
    assert sum(z**k/factorial(k) for k in range(60))>10**6
print('21 distinct frequencies; passive <= .075; conditional pointer > .1484')
print('24000 independent blocks of four: each one-sided error < 1e-6')
