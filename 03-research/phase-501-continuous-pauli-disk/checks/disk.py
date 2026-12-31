from fractions import Fraction as F
from math import factorial
def ex(t):
    return 1/sum(F(t)**i/factorial(i) for i in range(75))
p=F(1,250000)
A=1/F('.1184')
n=50000
assert n*(1-p)*F('.8')*A*F('.0001')/2>16
edge=2*(1+16+128)*ex(15)+2*(n*p)**3/6
e=F(".01")
assert 2*n*(F(".8")*e)**2*2>12
eff=2*ex(12)+4*ex(25)
s=4/(F('.8')*A*F('.056')*(n-3))
bias=F(10,512)+F(10*324,56000)+4*p
var=2*s+512*s*s
assert 2*n*(F('.8')*2*e)**2>25
# Lower bound on both survivals, via third rank of uniforms.
surv=2*(1+20+200)*ex(19)
delta=2*e+4*e**2+F('.0008')
margin=F('.18')*(1-delta)-delta-bias
assert margin>0
risk=edge+eff+surv+var/margin**2
B=10**8
loss=2/(F('.0003')*F('.0296')*B**2)
tv=F('.0016')
assert 2*n*loss<tv**2
for label,x in [('ideal failure',risk),('band failure',risk+tv),('marginal success',F('.18')**2+tv)]:
    print(label,'upper millionths',-(-x.numerator*10**6//x.denominator))
assert risk+tv<F('.08')
