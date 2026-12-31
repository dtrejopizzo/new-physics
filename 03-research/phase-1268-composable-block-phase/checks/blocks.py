from fractions import Fraction as F
from itertools import product
cases = 0
for b in range(2,8):
    for m in product(range(1,4),repeat=b):
        c=[F(sum(m[i:]),sum(m)) for i in range(b+1)]
        a=[c[i+1]/c[i] for i in range(b)]
        for i in range(1,b):
            assert c[i]-a[i-1]*c[i-1]==0
        assert [c[i]-c[i+1] for i in range(b)]==[F(x,sum(m)) for x in m]
        for i in range(b):
            assert c[i]==sum(F(x,sum(m)) for x in m[i:])
        cases+=1
for k in range(-100,101):
    for j in range(1,32):
        x=F(k,j)
        q=x//1
        assert (q+1-x)*q+(x-q)*(q+1)==x
print(cases,"partitions,",201*31,"rounding means")
