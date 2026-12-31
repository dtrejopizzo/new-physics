from fractions import Fraction as F
n=6250
grid=4096
gain=F(27,5)
assert n*16==100000
assert F(1,2)*F(99,100)**8*F(99,100)>F(45,100)
lo=gain*F(45,100)**2*F(48,100)
hi=gain/4
for t in (lo,hi):
    assert max(abs(1-t),F(1,3))+t/24<=F(1,2)
# pi>31/10 by inscribed regular dodecagon
assert (2-(F(31,120))**2)**2>3
quad=hi*9/(8*grid)
bias=F(5,62)+quad
variance=gain**2/(2*n)
risk=bias*bias+variance
baseline=2*(F(1,4)**2/6-F(1,4)**4/120)
assert risk<F(91,10000) and baseline>F(207,10000)
assert 1-risk/baseline>F(56,100)
print('gain range',lo,hi)
print('bias norm cap',bias,'variance cap',variance)
print('risk upper',risk,'synchronized lower',baseline)
print('fractional reduction exceeds 56 percent')
