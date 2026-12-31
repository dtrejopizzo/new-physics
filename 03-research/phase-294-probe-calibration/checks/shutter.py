from fractions import Fraction as F
from math import factorial
A=[F(i,100)-F(1,1000) for i in [99,95,85,99]]
a,b,c=[n*x*y for n,x,y in zip([6,5,6],A,A[1:])]
B=5*F(951,1000)*F(851,1000)
lo=(2*b*(a+c)-F(5,2)*B*B)/97
print('ideal lower',lo)
assert lo>F(46,100)
assert lo>F(464,1000)
assert F(181,100)**2-F(5,4)*F(181,100)-1>0
assert lo-2*F(181,100)*F(1,10**5)>F(4639,10000)
# at most one leak per 7500 pilots
assert 1000*(2497+7500*3)*2497**7499<2*2500**7500
assert 2*7500*7499*F(1,10**10)/2<F(57,10000)
E=2*84999*F(304,10000)**2/(9*F(89,16))
print('Hoeffding exponent',E)
assert sum(E**i/factorial(i) for i in range(16))>F(1000,44)
