from fractions import Fraction as F
from itertools import product
C=(1,0,-1,0)
for e in [F(1,2),F(1,8)]:
    for z in range(4):
        vals=[]
        for u,v in product(range(4),repeat=2):
            x=1
            y=u%2
            avg=sum((1+2*e*C[(u+p+x*z)%4])*(1+2*e*C[(v+p+y*z)%4]) for p in range(4))/4
            assert avg==1+2*e**2*C[(u-v+(x-y)*z)%4]
            vals.append(avg-1)
        assert sum(vals)==0
        assert sum(x*x for x in vals)/16==2*e**4
        assert sum((sum(row)/3)**2 for row in product(vals,repeat=3))/16**3==2*e**4/3
    print(e,2*e**4/3)
