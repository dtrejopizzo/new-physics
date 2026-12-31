from fractions import Fraction as Q
from itertools import product
count=0
for i,j in product(range(1,20),repeat=2):
    e,r=Q(i,20),Q(j,20)
    a,b=e*r*(1-r),min(1-r,r*(1-e)/e)
    s=a/(a+b)
    f=s*b
    assert f==(1-s)*a and f<e/4
    d=1-min(1,r/e)
    c=(1-r-e*d)/(1-e)
    assert 0<=d<=c<=1 and (1-e)*(c-d)==b
    for l in [r,min(1,r/e)]+[Q(t,20) for t in range(21) if e*t<=20*r]:
        L=min(r,(r-e*l)/(1-e))
        assert (1-s)*(L+e*l*(1-L))+s*l<=r+f
        count+=1
    for n in (2,3,7,31):
        p=1/(n-(n-1)*e)
        z=min(e,1-(1-p)/((n-1)*p))
        U=(1-e)*p+e/n
        W=(1-z)*p+z*p/n
        assert W==Q(1,n) and U-W==e*(1-p)/n
        assert U-W<=e*(1-U)*U
print(count,'risk comparisons and',361*4,'symmetric thresholds passed')
