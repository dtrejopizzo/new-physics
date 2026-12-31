from fractions import Fraction as F
from math import factorial
def ex(t):
    return 1/sum(F(t)**i/factorial(i) for i in range(75))
p=F(1,250000)
D=F(".03")-2*F(".0003")*(1-F(13,35))
A=1/(4*D)
n=50000
assert n*(1-p)*F('.8')*A*F('.0001')/2>16
edge=2*(1+16+128)*ex(15)+2*(n*p)**3/6
e=F(".01")
assert 2*n*(F(".8")*e)**2*2>12
eff=2*ex(12)+4*ex(25)
s=4/(F('.8')*A*F('.056')*(n-3))
bias=F(10,512)+F(10*324,56000)+4*p+F(1,250000)
var=2*s+512*s*s
assert 2*n*(F('.8')*2*e)**2>25
# Lower bound on both survivals, via third rank of uniforms.
surv=2*(1+20+200)*ex(19)
delta=2*e+4*e**2+F('.0008')
margin=F('.18')*(1-delta)-delta-bias
assert margin>0
risk=edge+eff+surv+var/margin**2
B=10**6
loss=24/(F(".0003")**3*D*B**4)
tv=F('.0018')
assert 2*n*loss<tv**2
for label,x in [('ideal failure',risk),('band failure',risk+tv),('marginal success',F('.18')**2)]:
    print(label,'upper millionths',-(-x.numerator*10**6//x.denominator))
assert risk+tv<F('.08')
assert F(9,5)-F(12,6)+F(4,7)==F(13,35)
assert 36-72+48==12
assert (F(22,7)*F('.00005')/(2*F('.03005')))**2/2<F(1,250000)
