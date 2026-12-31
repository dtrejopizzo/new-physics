from itertools import product
signs=(-1,1)
edges=[]
for x,y in product(range(2),repeat=2):
    for s,t in product(signs,repeat=2):
        H=(-1)**(x*y)*s*t
        d=(-1)**y if x==0 else -H
        w=1+H*(-1)**y if x==0 else 1
        if w: edges.append((2*x+(s>0),2*y+(t>0),H,d,w))
def score(u):
    def f(i,j,H,d,w):
        if u[i]*u[j+4]!=H:return 0
        return w*(18 if u[i]==d else 11)
    return [f(*e) for e in edges]
tab={u:score(u) for u in product(signs,repeat=8)}
assert max(map(sum,tab.values()))==174
from fractions import Fraction as F
for i,e in enumerate(edges):
    best=max(row[i] for row in tab.values())
    assert best==18*e[-1]
    free=max(sum(row)-row[i] for row in tab.values())
    forced=max(sum(row)-row[i] for row in tab.values() if row[i]==best)
    assert free==174 and forced==174-best
print('all 12 deletions: free 174, forced 138 or 156')
# D <= 16, norm <= .36, ball radius .02
R=F('.36')
b=F('.02')
lo=1-R*b-R*R/2
hi=1/(1-R*b)
loss=174*lo-156*hi-18*hi/8
hit=7*lo*32-174*hi
assert min(hit,loss)>1
assert 2*b>F(2,100)
assert 11*F(1,200)**2<b*b
assert F(1,100)*F(3,10)>F(1,400)
print('gain margins above 1 in integer units')
