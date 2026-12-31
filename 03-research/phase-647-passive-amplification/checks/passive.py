from fractions import Fraction as F
from itertools import product
# Also verify two-mode polytope extremal identities on a rational grid.
def tv(x,y,c,d):
    j=x*d+y*c
    return (abs(j)+abs(j-x-y)+abs(x-j)+abs(y-j))/2
for i,j in product(range(21),repeat=2):
    c,d=F(i,20),F(j,20)
    assert tv(F(1),F(1),c,d)==1+abs(c+d-1)
    assert tv(F(1),F(-1),c,d)==1+abs(c-d)
for k in (2,3,4,8,16):
    delta=F(1,100*k)
    r=F(1,200*k*k)
    eta=k*(2*r+r*r)
    ratio=k*(1-delta)**(k-1)*(1-eta)/(1+eta)
    assert ratio>F(97,100)*k
    print(k,'conditional ratio lower floor per million',int(ratio*10**6))
