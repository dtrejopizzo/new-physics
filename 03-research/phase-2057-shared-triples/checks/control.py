from fractions import Fraction as F
from itertools import product
from math import prod
# u=(1,phase)/sqrt(2), two reflected triangles
phases=[(1,0),(F(-3,5),F(4,5)),(F(-3,5),F(-4,5)),(-1,0),(F(3,5),F(4,5)),(F(3,5),F(-4,5))]
a=[F(x,16) for x in (6,5,5,0,0,0)]
b=a[3:]+a[:3]
m=[(2*x+3*y)/5 for x,y in zip(a,b)]
def cells(weights):
    assert sum(weights)==1
    assert all(sum(w*p[k] for w,p in zip(weights,phases))==0 for k in (0,1))
    t=[]
    for i,(w,(x,y)) in enumerate(zip(weights,phases)):
        r,s=F(i+1,30),F(7-i,40)
        t.append(w*((r-s*y)**2+(s*x)**2)/2)
    h=F(27,500)
    for bits in product((0,1),repeat=6):
        yield prod(h if j else 1-h for j in bits)*(1+sum(v*(j-h)/(h*(1-h)) for j,v in zip(bits,t)))
A,B,M=map(lambda w:list(cells(w)),(a,b,m))
assert all(min(row)>0 and sum(row)==1 for row in (A,B,M))
assert all(2*x+3*y==5*z for x,y,z in zip(A,B,M))
print('positive normalized laws 3, exact mixture cells',len(M))
