from fractions import Fraction as F
from itertools import product
from math import comb
count=0
for u in product(range(1,4),repeat=3):
    p=[F(i,sum(u)) for i in u]
    for x in product((-1,0,1),repeat=6):
        mean=sum(p[i]*(x[i]+x[i+3])/2 for i in range(3))
        var=sum(p[i]*((x[i]-mean)**2+(x[i+3]-mean)**2)/2 for i in range(3))
        a=[F(x[i]+x[i+3],2) for i in range(3)]
        b=[F(x[i]-x[i+3],2) for i in range(3)]
        assert var==sum(p[i]*((a[i]-mean)**2+b[i]**2) for i in range(3))
        assert sum(p[i]*(x[i]-x[i+3])**2/2 for i in range(3))==2*sum(p[i]*b[i]**2 for i in range(3))
        count+=1
for n in range(1,21):
    for w in range(5):
        b=[sum(comb(n,t-j) for j in range(w+1) if 0<=t-j<=n) for t in range(n+w+1)]
        for l in range(w+2,32):
            assert any(b[t]*b[t-l] for t in range(l,len(b)))==(n>=l-w)
r=1
while F(3,4)**r>=F(1,100):
    r+=1
print(count,"variance splits and finite support checks passed")
print(r,"pairs, missed dephasing probability",F(3,4)**r)
