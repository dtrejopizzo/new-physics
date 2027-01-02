from fractions import Fraction as F
from itertools import combinations,product
a=b=c=d=0
for i,j in combinations(range(8),2):
    for u,v in product((-1,1),repeat=2):
        x=(i<4)-(j<4)
        y=u*(i<4)-v*(j<4)
        a+=x*x
        b+=x*y
        c+=x*x*y*y
        d+=(1-x*x)*y*y
assert [F(t,18) for t in (a,b,c,d)]==[F(32,9),0,F(32,9),F(8,3)]
for k in range(6,106):
    t=F(1,k)
    x,y=(1-t*t)/(1+t*t),2*t/(1+t*t)
    z,w=x*x-y*y,2*x*y
    m=(x+z)/2
    b=-m/(4*y*(x-z))
    a=-2*b*z
    assert 2*(a*y+b*w)==-m and a*w+b*2*w*z==0
print("112 assignments and 100 exact skew tangents OK")
