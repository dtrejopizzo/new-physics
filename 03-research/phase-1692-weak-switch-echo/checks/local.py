from fractions import Fraction as F
from itertools import product
def cs(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)
cases=0
for t,p,d,b in product([F(-2),F(1,3),F(1)],[F(0),F(1,7),F(1,2)],[F(0),F(1,9),F(1)],range(2)):
    (c,s),(u,v)=table=cs(F(1,2)),cs(t)
    loss=2*p*(1-c*u-s*v)+2*d*max(s*s,v*v)
    avg=0
    for flips in product(range(2),repeat=8):
        i=b
        m=1
        for j,f in enumerate(flips,1):
            i^=f
            if j%4==2:
                x,y=table[i]
            if j%4==0:
                m*=x*table[i][0]+(1-d)**2*y*table[i][1]
        avg+=m*p**sum(flips)*(1-p)**(8-sum(flips))
    assert 1-avg<=2*loss
    if d==0:
        assert avg==(1-2*p*(1-p)*(1-c*u-s*v))**2
    cases+=1
print(cases,"conditional two-cycle cases passed")
