from fractions import Fraction as F
from math import factorial
# Two reflected tent perturbations, n independent saturated coordinates.
N=100000
n=10
width=F(1,2*n)
amplitude=width/2
norm2=2*n*width**3/12
assert norm2==F(1,48*n*n)
# exp(1)<3 and pi>3. Difference of profiles at most 2*amplitude.
tv=N*2*amplitude/factorial(n)
assert tv<F(14,10000)
assert (1-tv)**2*norm2>F(144,10000)**2
# Interpolation at |t| <= pi*m/2 with 32m nodes, m>=1.
assert 3*(F(4,2)+1)/32<F(1,3)
print('N',N,'TV upper',tv,'half-distance squared',norm2,'expected L2 risk > 0.0144')
