from fractions import Fraction as F
from itertools import product
from collections import defaultdict
# Plus singles + and -, plus double and vacuum, conditional minus inputs.
rows=[(1,1,0,2,4),(-1,0,1,2,-4),(1,0,1,1,0),(-1,1,0,1,0),(2,0,0,1,0),(0,1,1,1,0)]
for g in range(2,6):
    groups=defaultdict(lambda:[0]*4)
    for z in product(rows,repeat=g):
        key=tuple(x[0] for x in z)
        a,b=[sum(x[i] for x in z) for i in (1,2)]
        w=1
        for x in z:w*=x[3]
        h=sum(x[4]//x[3] for x in z)
        for i,v in enumerate((w,w*h,w*a*b,w*a*b*h)):groups[key][i]+=v
    cov=energy=F(0)
    for key,(w,d,b,c) in groups.items():
        m=sum(abs(x)==1 for x in key)
        u=sum(x for x in key if abs(x)==1)
        r=F(c*w-b*d,g*w*w)
        assert F(d,w)==F(4*u,3)
        assert r==-F(4*(m-1)*u,27*g)
        cov+=F(w,8**g)*r*u
        energy+=F(w,8**g)*r*r
    assert cov==-F(g-1,12)
    assert energy==F(16,729*g*g)*(g*(g-1)*(g-2)*F(3,4)**3+g*(g-1)*F(3,4)**2)
    print(g,len(groups),cov,energy)
assert 16*F(16,729)*F(3,4)**3==F(4,27)
print('one-axis limiting increment',F(4,27))
