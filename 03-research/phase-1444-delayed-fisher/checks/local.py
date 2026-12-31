from fractions import Fraction as F
from itertools import permutations
eps=F(1,10**32)
a=[F(i,10) for i in [7,9,11,13]]
b=min(abs(2/(x+y)-(1/x+1/y)/2) for x,y in permutations(a,2))
r=72*eps/((1-6*eps)*b)
gap=F(1,10**80)
root=F(1,10**40)
assert root**2==gap
score=4*root
proj=80*score
edge=(2*proj+score)/(eps*b)+2*r
ratio=3*edge*8
assert ratio<F(1,2)
print('ratio in millionths rounded up',-(-ratio*10**6//1))
