from fractions import Fraction as F
from math import comb
# Polynomial in slack l and y. Construct power coefficients explicitly.
e=F(87,1000)
c=F(1,5)
a=[1,-2,1]
r=[e,-c,0]
p=[r[i]-(r[i-1] if i else 0) for i in range(3)]
power=[[8*p[i],-8*p[i],-8*(p[i]+r[i]),8*p[i],a[i]] for i in range(3)]
def basis(k,i,n):
    return F(comb(k,i),comb(n,i))
grid=[[sum(power[i][j]*F(434,1000)**i*basis(s,i,2)*basis(t,j,4) for i in range(s+1) for j in range(t+1)) for t in range(5)] for s in range(3)]
def split(v):
    left,right=[],[]
    while v:
        left.append(v[0])
        right.append(v[-1])
        v=[(x+y)/2 for x,y in zip(v,v[1:])]
    return left,right[::-1]
def certify(g,depth):
    if min(map(min,g))>0:
        return 1
    assert depth<30
    return sum(certify(list(zip(*child)),depth+1) for child in zip(*(split(row) for row in g)))
print('positive rectangles',certify(grid,0))
assert 1-5*F(895,1000)**2/4<0
def gap(b):
    k=2*b*b
    p=F(1,4)+k*k
    m=F(1,2)-p
    assert 5*k>=2*m
    return 3*k-p-F(192,1000)*m
lo,hi=221900000000,230000000000
assert gap(F(lo,10**12))<0<gap(F(hi,10**12))
while hi-lo>1:
    mid=(lo+hi)//2
    if gap(F(mid,10**12))<0:
        lo=mid
    else:
        hi=mid
assert gap(F(lo,10**12))<0<gap(F(hi,10**12))
print('sufficient exclusion endpoint in trillionths',lo,hi)
