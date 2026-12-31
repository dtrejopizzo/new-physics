from fractions import Fraction as F
from math import factorial
b=F(1,10000)
width=F(1,20)
D=1+2*width/3
assert sum(F(8)**i/factorial(i) for i in range(20))>2900
assert sum(F(7,10)**i/factorial(i) for i in range(6))>2
# Cut at 40, weighted centroids of 4096 equal cells.
tau=5*F(7,10)*D
bias=b/(2*(1-b))+F(1,5800)+F(7,2)*(2*F(22,7))**2*F(40,4096)**2/8
assert bias<F(1,100)
V=2*tau*(F(1,4)+bias)+tau*tau/4
groups=-(-20*V/F(3,100)**2//1)
assert V/groups<=F(1,20)*F(3,100)**2
print('bias upper millionths',-(-bias*10**6//1))
print('group count and total trials',groups,groups*2*10000)
print('finite grid modes',2*4096)
