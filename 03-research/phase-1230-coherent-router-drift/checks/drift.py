"""Rational bounds for randomized audits, no synthetic observations."""
from fractions import Fraction as F
from math import factorial
def partial(x,n):
    return sum(x**i/F(factorial(i)) for i in range(n+1))
assert partial(1,4)>F(8,3)
assert partial(F(7,10),4)>2
assert partial(6,13)>300
assert partial(1,5)+F(1,720)*F(7,6)<F(11,4)
N=100000
cost=F(1,2000)+2*20*F(1,100)**2/4
bad,good=F(35,10000),F(5,10000)
assert N*bad/20-14*F(7,10)>6
assert 15-N*good*F(7,4)/10>6
null=F(9,10)*(F(1,5)+cost+F(32,5)*bad)
alt=F(9,10)*(F(3,10)*F(88,100)-cost-F(32,5)*good)
cut=F(22,100)
assert min(cut-null,alt-cut)>F(12,1000)
assert N*F(12,1000)**2/2>6
assert F(96,100)**3>F(88,100)
assert F(90*10,4*700**2)<good
print('Null mean at most',null,'power mean at least',alt)
print('Two tails each below 1/300. Total error below 1/150 per direction.')
