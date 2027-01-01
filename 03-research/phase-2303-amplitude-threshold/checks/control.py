from fractions import Fraction as F
from itertools import product
for d in range(3):
    assert sum(w*s**d for w,s in zip((F(3,2),-F(3,5),F(1,10)),(1,4,9)))==int(d==0)
def rounding(z,t):
    a=z//8
    return a+int(t<z-8*a)
count=0
for x,y in product((-12,-7,-3,0,2,5,11),repeat=2):
    total=reuse=0
    for a,b,s in product(range(8),range(8),(-1,1)):
        total+=s*(rounding(x,a)+s*rounding(x,b))*(rounding(y,a)+s*rounding(y,b))
        reuse+=s*(1+s)**2*rounding(x,a)*rounding(y,a)
    assert F(total,256)==F(x*y,64)
    if x==y==2:
        assert F(reuse,256)!=F(x*y,64)
    count+=1
print(count,'replica moments, shared-copy failure and three extrapolation identities')
