"""Exact constants and a two-port open dilation by signed permutations."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import factorial
def partial(x,n):
    return sum(x**i/F(factorial(i)) for i in range(n+1))
assert partial(F(1,2),4)>F(51,31)
assert partial(F(7,10),4)>2
assert partial(1,5)+F(7,6*720)<F(11,4)
assert partial(5,10)>100
for perm in permutations(range(4)):
    moments=[]
    for j in range(3):
        for C in combinations(range(2),j):
            moments.append(int({perm[i] for i in C}==set(C)))
    for bath in product(range(2),repeat=2):
        matches=0
        for xy in product(range(2),repeat=2):
            full=xy+bath
            matches+=all(full[perm[i]]==xy[i] for i in range(2))
        assert matches==sum(moments)
print('All 24 four-mode permutations and four bath strings verified')
n=100000
bad,good,err=F(25,10000),F(4,10000),F(5,10000)
c=F(15,10000)
threshold=F(196,1000)
upper=F(4,5)*(F(1,5)+c+F(51,5)*(bad+err))
lower=F(4,5)*(F(27,100)-c-F(51,5)*(good+err))
assert min(threshold-upper,lower-threshold)>F(1,100)
assert n*bad/10-18*F(7,10)>5
assert 19-n*good*F(7,4)/5>=5
assert n*F(1,100)**2/2==5
print('Upper null',upper,'lower alternative',lower,'each combined tail below 1/50')
