from fractions import Fraction as F
from itertools import product
# P and Q stand for full-cut and residual contractions acting on unit input
vectors=[(F(3,5),F(4,5)),(F(-1),0),(0,0),(F(1,2),F(-1,3))]
norm=lambda a:sum(x*x for x in a)
count=0
for d,u,v in product([F(1,100),F(1,3),F(1)],vectors,vectors):
    q=d**3
    a=[q*x+(1-q)*y for x,y in zip(u,v)]
    assert q*norm([x-y for x,y in zip(u,a)])<=1-norm(a)
    count+=1
print(count,"endpoint variance checks")
for m,h in product([10,100,1000,10000],[10,100,1000]):
    k=1
    while (m+h)>F(h,100)*2**k:
        k+=1
    assert k*h<=12*(m+h)
    assert F(3,2)**10>3
print("12 screening budgets passed")
