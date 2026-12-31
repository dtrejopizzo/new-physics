from fractions import Fraction as F
from math import factorial
n,m=50000,30000
p=F(4,5)**2
def exp_bound(x):
    return 1/sum(x**i/factorial(i) for i in range(30))
assert 2*n==100000
tail=exp_bound(2*(n*p-m)**2/n)+2*exp_bound(m*F(2,100)**2/2)
assert tail<F(1,200)
print('purity failure upper millionths',int(tail*10**6)+1)
