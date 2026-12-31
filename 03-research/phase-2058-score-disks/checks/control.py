from fractions import Fraction as F
from itertools import product, combinations
from math import prod
c=[(1,0),(F(-3,5),F(4,5)),(F(-3,5),F(-4,5))]
m=[F(3,8),F(5,16),F(5,16)]
assert sum(m)==1 and all(x*x+y*y==1 for x,y in c)
assert all(sum(w*p[k] for w,p in zip(m,c))==0 for k in range(2))
r=[]
for p,q in combinations(c,2):
    r.append(sum((x-y)**2 for x,y in zip(p,q))*F(1,4))
    assert sum((x+y)**2 for x,y in zip(p,q))*F(1,4)<=F(4,5)
assert max(r)==F(4,5)
print('squared pair and triple heights',max(r),1)
b=F(27,500)
X=list(product((0,1),repeat=3))
B={x:prod(b if j else 1-b for j in x) for x in X}
z={x:[(j-b)/(b*(1-b)) for j in x] for x in X}
t=[F(1,12),F(1,9),F(1,17)]
v=[F(1,80),F(-1,60),F(1,55)]
def law(skip):
    def part(x,w):
        return sum(a*y for i,(a,y) in enumerate(zip(w,z[x])) if i!=skip)
    return ({x:B[x]*(1+part(x,t)) for x in X},{x:B[x]*part(x,v) for x in X})
def score(p,d,f):
    return sum(2*d[x]*f[x]-p[x]*f[x]**2 for x in X)
p,d=law(None)
f={x:d[x]/p[x] for x in X}
assert score(p,d,f)==sum(d[x]**2/p[x] for x in X)
for i in range(3):
    p,d=law(i)
    assert sum(p.values())==1 and sum(d.values())==0
    g={x:sum(w*f[x[:i]+(j,)+x[i+1:]] for j,w in enumerate((1-b,b))) for x in X}
    def loss(w):
        return sum(w[x]*(f[x]-g[x])**2 for x in X)
    assert score(p,d,g)-score(p,d,f)==loss(p)>=(1-F(72,100)/(1-b))*loss(B)>0
print('exact score and three positive deletion penalties')
