from fractions import Fraction as F
n,L=500,512
assert L>=n+2
# Nonzero density phases, two sets per fold
print("phase gates", (n-1)*(L-1)+n*(n+1)//2)
base=F(1441,10**6)-(F(22,7)/502)**2
R=F(164060204,10**12)
for drift,angle in [(0,195),(5000,110),(6160,13)]:
    s,e=F(drift,10**6),F(angle,10**6)
    assert e*e*n < 1 # minimum sine and cosine on interior branches
    score=(1-R/2)*(1-s*s/2)*(1-e*e/2)**(2*(n-1))
    risk=base+2*(1-score)
    assert risk<F(1604,10**6)
    print(drift,angle,"microrad, total strictly below",(risk*10**12)//1+1,"/ 10^12")
# Integer path multiplicities and no cyclic wrap on the accepted branch
from math import comb
a=[1,1]
for t in range(2,n+1):
    b=[0]*(t+1)
    for j,v in enumerate(a):
        for bit in (0,1):
            assert (j+bit)%L==j+bit
            b[j+bit]+=v
    assert b==[comb(t,k) for k in range(t+1)]
    a=b
