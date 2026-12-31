"""Rational shot ledger under the composite response class."""
from fractions import Fraction as F
from math import factorial
p,R,g,b=F(4,5),F(1,9),F(9,10),F(94,100)
m,k,n=25000,22000,53000
a=19000
assert m+k+n==100000
assert (p*R)**2+(1-p)**2<F(219,1000)**2
cut=F(244,1000)
gap=min(cut-F(219,1000),p*g*R+(1-p)*b-cut)
assert m*gap*gap/2>=7
assert sum(F(7**j,factorial(j)) for j in range(15))>1000
assert 2*(m*p-a)**2/m==80 and 80**8>10**10*factorial(8)
upper=(F(4,n)+F(1,72)*(F(1,a)+F(1,k))/R**2)/g**2+F(1,72*10**10)
d2=1-b*b
lower=4/(100000*d2/(1-d2/72)+288*10)
print("test gap",gap,"risk upper",upper,"risk lower",lower)
assert upper<F(230,10**6)<F(274,10**6)<lower
