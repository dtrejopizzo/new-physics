from fractions import Fraction as F
from math import factorial
N=100000
d=F(4,5)
J=(d/2)**2/(3*d/2-d*d)
assert J==F(2,7)
eps=F(1,10**15)
assert 2*N*F(1,2**127)<eps**2
assert 128*3**2>128
low=F(139,10**6)+4*eps
assert low*N*J<4*(1-low/2)**2
A2=3*d*d/4
assert A2==F(12,25)
assert 2*F(1,10)**2/A2<F(21,100)**2
assert sum(F(20**j,factorial(j)) for j in range(65))>4*10**8
fail=F(1,10**8)
var=d/(42000*A2)
assert 2*4000+42000==N//2
assert 42000*A2*F(19,100)**2/2>40
assert 2*F(1,4*10**8)**2<F(1,10**15)
assert F(4,10)**2 < (1-F(4,10)**2)**3
bias=var+4*fail+10*eps
upper=2*(var/(1-F(4,10)**2)+16*fail)+2*bias**2+4*eps
assert upper<F(95,10**6)
print('matched risk > 139/1000000')
print('partner risk < 95/1000000')
print('ideal pair Fisher',J,'partner quadrature',A2/d)
