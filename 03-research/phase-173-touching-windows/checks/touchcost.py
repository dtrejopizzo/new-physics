from fractions import Fraction as F
from math import factorial
L,B,M=8192,25,400000
a=F(3,2*B)
row=4*F(6,L)*F(4,L)**16*factorial(7)*factorial(8)/a**17
print('correlation distance upper in 1e-24',-(-M*row*10**24//1))
assert M*row+F(82265080,10**15)<F(1,4000000)
