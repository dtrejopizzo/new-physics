from fractions import Fraction as F
from math import comb,isqrt
Q=10**15
def root(x):
    i=isqrt(x.numerator*Q**2//x.denominator)
    return F(i,Q),F(i+1,Q)
def law(n,l,s):
    return comb(n,l)*(1-s)**l*s**(n-l) if l<=n else F(0)
def test(m,s):
    lo=hi=chi=0
    for l in range(m+1):
        p,q=law(m-1,l,s),law(m,l,s)
        assert p/q==(m-l)/(m*s)
        chi+=q*(p/q-1)**2
        a,b=root(p*q)
        lo+=a;hi+=b
    assert chi==(1-s)/(m*s)
    assert 1-hi>=(1-s)/(8*m*s) / (1+(1-s)/(4*m*s))-F(2*m+2,Q)
    assert 1-lo<=chi/2+F(2*m+2,Q)
    return lo,hi
for s in [F(1,2),F(9,10),F(99,100)]:
    prev=0
    for m in range(1,65):
        lo,hi=test(m,s)
        assert lo>prev
        prev=hi
        if m in (1,4,16,64):
            print(s,m,int(lo*10**9),int(hi*10**9)+1,int(lo**100*10**9))
