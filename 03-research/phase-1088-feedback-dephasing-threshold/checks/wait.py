from fractions import Fraction as Q
from itertools import product
w=[(a,b,a*b,1) for a,b in product((-1,1),repeat=2)]
for x,y in product(w,repeat=2):
    assert sum(a*b for a,b in zip(x,y))==4*(x==y)
# Phase with rational cosine and sine by tangent half-angle.
for n in (1,2,8,64,512):
    r=Q(1,n)
    c=(1-r*r)/(1+r*r)
    s=2*r/(1+r*r)
    assert c*c+s*s==1
    wrong=3*((c-1)**2+s*s)/16
    assert wrong==1-((3+c)**2+s*s)/16
    assert wrong<=4*r*r and s>=r
    print(n,s,wrong)
