"""Exact budget bookkeeping and reflected-pointer tradeoff."""
from fractions import Fraction as F
from math import isqrt
c=F(5,18)
eta=F(4,5)
count=0
for n in range(1,65):
    for k in range(1,4*n+1):
        p=max(0,2*n-k)
        d=max(0,k-2*n)
        copies=2*(n+p)+d
        kept=2*(k+3*p)
        assert kept==2*copies and copies<=6*n
        for mass in [F(0),c*k,F(3,10)*k]:
            assert 2*(mass+F(5,6)*p)-c*kept==2*(mass-c*k)
        count+=1
print("integer budgets",count)
# Hypothetical margins only. No physical improvement is assumed.
for n,gap in [(2,F(1,50)),(5,F(1,1000))]:
    threshold=(n/(eta**2*gap))**2/2
    pairs=int(threshold)+1
    assert 2*pairs*(eta**2*gap)**2>n*n
    assert 2*(pairs-1)*(eta**2*gap)**2<=n*n
    print("conditional",n,gap,"sufficient inputs",2*n*pairs)
for n in range(1,50):
    m=2*n*n
    s=F(isqrt(2*m))
    assert (s/(2*m)+1/s)/2==1/s
print("balanced pointer errors OK")
