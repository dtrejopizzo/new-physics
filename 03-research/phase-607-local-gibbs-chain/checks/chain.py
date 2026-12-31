from fractions import Fraction as F
from itertools import product
for r in map(F,['-9/10','-1/3','0','1/3','9/10']):
    a=(1+r)/2
    b=1-a
    for i in range(5):
        raw=[F(0)]*5
        score=F(0)
        for x in product(range(2),repeat=5):
            p=F(1,2)
            for j in range(4):
                p*=a if x[j]==x[j+1] else b
            if x[i]: continue
            y=list(x)
            y[i]=1
            for j in range(5): raw[j]+=p*y[j]
            if not y[1] and not y[3]:
                score+=p*(1 if y[2] else -(b/a)**2)
        assert score==(i==2)*a*a/2
        for j in range(5):
            assert raw[j]==(F(1,2) if i==j else (1-r**abs(i-j))/4)
    print(r,'adjacent phase',a/2,'three-site gain',a*a/2)
for n in (4,16,64):
    r=F(-1,3)
    e=sum(abs(2*(-1)**j-sum((-1)**i*r**abs(i-j) for i in range(n))) for j in range(n))/(4*n)
    assert e<=F(3,8*n)
    print(n,'diagonal residual l1',e)
