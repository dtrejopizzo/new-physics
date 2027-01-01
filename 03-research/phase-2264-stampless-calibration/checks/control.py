from fractions import Fraction as F
from math import comb, factorial
# Affine coordinate control. Match powers 0,...,m-1 using two
# endpoint mixtures in the quarter-width displacement interval.
for m in range(1,9):
    n=m+1
    h=F(1,4*n+2)
    step=h/(2*n)
    points=[F(1,2)-h/4+i*step for i in range(n+1)]
    weights=[F((-1)**i*comb(n,i),2**(n-1)) for i in range(n+1)]
    assert sum(w for w in weights if w>0)==1
    assert max(abs(t-F(1,2)) for t in points)<=h/4
    def gap(k):
        return sum(w*t**(k+1)/(k+1) for w,t in zip(weights,points))
    assert all(gap(k)==0 for k in range(m))
    assert abs(gap(m))==factorial(m)*step**n/2**m
    # Scale identities for the bounded fit
    a=F(1,2*m+4)
    assert 2*a*(m+1)-1==-2*a
    assert 2*m*a-2*(m+1)*a==-2*a
    print('order',m,'first unmatched mass',abs(gap(m)),'sufficient profile exponent',(m+1)*a)
