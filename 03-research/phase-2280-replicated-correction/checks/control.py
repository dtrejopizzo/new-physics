from fractions import Fraction as Q
from math import floor,ceil
for i in range(1,101):
    t=Q(1,2)+Q(i-1,200)
    k=max(Q(5,3),1/t)
    d=(7-3*k)/2
    r=floor((2*k+2)/d)+1
    m=ceil(4/d)
    assert r*d>2*k+2 and m*d/2>=2
    assert 7-k+Q(10,7)>=6 and 14-4*k>=6
assert 14-4*Q(7,3)<6
for i in range(100):
    k=2+Q(i,100)
    D=5+2*k
    assert D-3*k-2>0 and D-2-Q(5,3)+2/k>=6
    assert D-k-2+10/(3*k)>=6 and 2*D-4-4*k>=6
for a in (Q(-1,6),Q(1,7)):
    b=a*Q(3,4)
    p=Q(5,6)
    assert 2*p*b-p*p*a+(b-p*a)**2/a==b*b/a
    den=a*Q(9,8)
    for m in range(1,16):
        assert sum((1-a/den)**j for j in range(m))/den==(1-(1-a/den)**m)/a

print('200 scale checks, failed extension regression, signed square and reciprocal identities pass')
