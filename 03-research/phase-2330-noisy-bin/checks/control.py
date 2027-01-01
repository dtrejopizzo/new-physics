from fractions import Fraction as F
from itertools import product
roots=((1,0),(0,1),(-1,0),(0,-1))
channels=[(F(i,8),F(j,8)) for i in range(8) for j in range(1,9-i)]
for a,b in channels:
    q=[a+b*(F(1,2)+F(x,8)-F(y,4)) for x,y in roots]
    assert sum(x*p for (x,y),p in zip(roots,q))/4==b/16
    assert sum(-y*p for (x,y),p in zip(roots,q))/4==b/8
assert sum(x*(F(1,2)+F(x,8)) for x,y in roots)/4==F(1,16)
count=0
for (a,b),(c,d) in product(channels,repeat=2):
    for x,y,u,v in product(range(2),repeat=4):
        assert (a+b*x-(a+b*y))*(c+d*u-(c+d*v))==b*d*(x-y)*(u-v)
        count+=1
print("channels",len(channels),"product cases",count)
count=0
for i,j in product(range(21),range(81)):
    x,t=F(i,160),F(j,160)
    for a in (F(k,32) for k in range(1,17)):
        goal=min(F(1,8),2*a/5)
        if 4*x+t<=F(1,2) and 3*x+t<=F(2,5):
            assert F(1,2)-3*x-(1-a)*t>=goal
            assert F(2,5)-2*x-(1-a)*t>=goal
        else:
            assert x+a*t>=goal
        count+=1
print("cutoffs",count)
