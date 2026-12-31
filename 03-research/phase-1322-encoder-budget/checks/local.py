from fractions import Fraction as F
from math import factorial
N=96000
p=F(1,12)
eta=F('.0005')
bias=F('.000001')
audit=F('.005')
eps=F('.00022')
assert F('1.15')**2>F('1.3')
assert 2*F('1.15')*bias+20*eta**2<eps*F('.7')/20
assert 2*F('1.15')*F('.000003')+20*F('.000003')**2<eps*F('.7')/20
def exp_lower(x):
    return sum(x**i/factorial(i) for i in range(125))
z=88000*((F('.075')-F('.0375'))**2/2-eps)
assert exp_lower(z)>2**20*10**12
gap=F('.15')*F('.85')-F('.075')-F('.15')*(2*audit+F('.01'))-2*eta
B=max(F('.15')/p,1/(1-p))
active=N*gap**2/(2*B**2)
assert exp_lower(active)>(N+1)*10**9
pi=F(22,7)
t=F('.0016')
assert 6*pi/t<12000 and 6*pi*pi/t**2<10**8
assert N*(1+2*F('.0135')+F('.00347')+F('.0034')+t+F('.006'))<100000
print('passive exponent before leakage',z,'false positive < 1e-12')
print('active exponent before conditioning',active,'fresh joint error < 1e-9')
print('compiled 0.0016 plus 0.006 overhead fits')
