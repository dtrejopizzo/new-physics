from fractions import Fraction as F
from math import factorial
k=6
v=F(4,5)
null=F(2,2**(k//2))
# At least one Cartesian coordinate exceeds .49 in magnitude.
assert (v*F(7,8))**2>2*F(49,100)**2
threshold=F(37,100)
assert threshold-null==F(49,100)-threshold
n=10000
exponent=n*(threshold-null)**2/8
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(81))
assert 4*tail(exponent)<F(1,10**7)
print('witness exponent',exponent,'family error below 1e-7 per null')
N=80000
pilot=10000
B=20
assert n+N+pilot==100000
# exact IMS bound for piecewise averages and independent visibility estimate
risk=1/F(B**2)+2*(4*F(B,N)+4*F(1,pilot))/v**2
print('integrated squared chord risk ceiling ppm',int(10**6*risk)+1)
assert risk<F(7,1000)
# M = ceil(n_total^(1/3)); Hellinger testing via overlaps
assert 46**3<100000<=47**3
assert F(1,24)<F(1,16)
print('universal squared chord lower bound at 100000',F(3,8)*F(1,4)*F(1,2)*F(1,12*47**2))
