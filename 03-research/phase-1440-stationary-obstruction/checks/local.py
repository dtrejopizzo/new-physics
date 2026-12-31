from fractions import Fraction as F
from itertools import combinations
a=[F(i,10) for i in [7,9,11,13]]
assert sum(a)==4
def coeff(x,y):
    return 2/(x+y)-(1/x+1/y)/2
assert all(coeff(x,y)==-(x-y)**2/(2*x*y*(x+y))<0 for x,y in combinations(a,2))
eps=F(1,1000000)
q=3*max(a)/min(a)
# B=(I+eps L)^-1(A^-1+eps J_A^-1 X)
err=eps*q*(3+q)/(min(a)*(1-eps*q))
rel=err/min(-coeff(x,y) for x,y in combinations(a,2))
assert rel<F(1,50) and 3*2*rel<F(1,4)
assert min(a)-3*eps*max(a)>(1+3*eps)/2
assert max(a)*(1+3*eps)<3*(1-3*eps)/2
print(err,rel,6*rel)
