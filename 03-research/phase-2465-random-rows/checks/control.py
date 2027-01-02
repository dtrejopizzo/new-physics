from itertools import product
from fractions import Fraction as F
for m in range(2,12):
 edges=[(i,j) for i in range(m) for j in range(i)]
 v=[(k%7)-3 for k in range(len(edges))]
 assert sum(sum(x*x for x,e in zip(v,edges) if i in e) for i in range(m))==2*sum(x*x for x in v)
 n=m-1
 z=list(range(1,n+1))
 assert sum(sum(x*y for x,y in zip(z,u))**4 for u in product((-1,1),repeat=n))<=3*2**n*sum(x*x for x in z)**2
for i in range(1,50):
 s=F(i,100)
 p=max(4*s+F(3,2),2*s+2)
 assert 2-p<=-2*s and F(3,2)-p<=-4*s
print('10 row traces, 10 sign fourth moments and 49 balances')
