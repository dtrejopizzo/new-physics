from fractions import Fraction as F
from math import comb
N=1414
p=F(1,100000)
R=F('.35')
l=F('.501702')
e=F('.955')
assert 2*N*l*e<1360
assert F('1.945')-F('.95')/(F('.9')*e)>F('.83')
assert F('.83')*636>1360*R
small=1-(N*F('.4')+52+N/400)/99**2-F('1e-6')
odd=N*p*(1-(N-1)*p)
low=small*odd*R**2
assert low>F('.0015')
d=11
bad=8*comb(d,6)*(N*p)**6
up=F(656585,10**9)+4*R**2*bad
assert bad<F('3e-8') and up<F('.00065661')
print('bare risk above .0015, protected risk below .00065661')
print('phase primitives per copy',8*d*2*2,'total',N*8*d*2*2)
d=9
bad=8*comb(d,5)*(N*p)**5
up=F(656585,10**9)+4*R**2*bad
assert up<F('.00065688')
print('nine-wire blocks: risk below .00065688, controlled phases',8*d*4*N)
