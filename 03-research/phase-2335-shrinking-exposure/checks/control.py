from fractions import Fraction as F
from itertools import product
count=0
for i,j in product(range(1,20),range(1,21)):
    k,s=F(i,20),F(j,20)
    t=min(1-k,s)
    g=k-t
    if g<=0:
        continue
    assert g==max(2*k-1,k-s)
    law=[(g,(1,1,1,1)),(t,(0,1,1,1)),(t,(1,1,0,1)),(1-k-t,(0,0,0,0))]
    assert sum(p for p,u in law)==1 and min(p for p,u in law)>=0
    q=[sum(p*u[r]*u[2+l] for p,u in law) for r,l in product(range(2),repeat=2)]
    assert min(q)==q[0]==g and sum(q)==4*k
    count+=1
print("extremal masks",count)
for a,b,c,d in product(range(1,6),repeat=4):
    aligned=F(a*c+b*d,6*(c+d))
    crossed=F(a*d+b*c,6*(c+d))
    assert aligned-crossed==F(a-b,6)*F(c-d,c+d)
print("matched mixtures",5**4)
