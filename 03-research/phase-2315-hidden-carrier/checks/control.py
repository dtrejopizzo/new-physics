from fractions import Fraction as F
from math import isqrt
for K in (100,1000,10000):
    for k in range(K,101*K//100+1):
        a=1+(F(k*k,K*K)-1)*F(49,36)/(F(1,4)-F(1,9))
        b=2-a
        assert min(a,b)>0 and 1+a+b==3
        assert (1+a/4+b/9)/(k*k)==F(49,36*K*K)
for alpha in (F(1,8),F(1,4),F(1,3)):
    assert (2*alpha/5<=F(1,10))==(alpha<=F(1,4))
# Square probabilities from rational points on the circle.
def root(x):
    y=F(isqrt(x.numerator),isqrt(x.denominator))
    assert y*y==x
    return y
def visit(p,r,t):
    if t==0 or p>2*r or 2*p<r:
        return root(p*r),F(0),abs(p-r),p+r if p>2*r or 2*p<r else F(0)
    a,b=(F(9,25),F(16,25)) if t%2 else (F(25,169),F(9,25))
    children=[visit(p*x,r*y,t-1) for x,y in ((a,b),(1-a,1-b))]
    mass,loss,diff,exitmass=map(sum,zip(*children))
    return mass,loss+root(p*r)*(1-root(a*b)-root((1-a)*(1-b))),diff,exitmass
for t in range(1,10):
    mass,loss,diff,exitmass=visit(F(1),F(1),t)
    assert mass+loss==1 and exitmass<=3*diff
print('carrier grids, crossover powers and nine exact stopped affinity trees')
