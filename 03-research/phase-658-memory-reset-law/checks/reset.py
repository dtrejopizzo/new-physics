from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(1+isqrt(10**24*x.numerator//x.denominator),10**12)
for r in [F(0),F(1,2),F(99,100)]:
    for L in range(1,10):
        a=[F(1)] if L==1 else [1/(1+r)]+[(1-r)/(1+r)]*(L-2)+[1/(1+r)]
        assert sum(a)==1+(L-1)*(1-r)/(1+r)
        for j in range(L):
            assert sum(w*r**abs(i-j) for i,w in enumerate(a))==1
    h=[F(1),F(-1),F(0),F(0)]
    var=sum((r*(i==j)+(1-r)/4)*(h[j]-r*h[i])**2/4 for i in range(4) for j in range(4))
    assert var==(1-r*r)*sum(x*x for x in h)/4
n=70000
r=F(9999,10000)
for blocks in (1,100):
    L=n//blocks
    # conservative uniform weights: use the smaller of block and long-run caps
    v=min(F(1,blocks),((1+r)/(1-r)-2*r/(1-r)**2*(1-1/(1+L*(1-r)))/L)/n)
    root=up(v)
    # use rational shrink t, plug true upper v in both terms
    t=1/(1+root)
    total=(up(F(3,4)*max(t*t*v,(1-t)**2))+t*up(F(61,1000)))**2
    print('blocks',blocks,'effective',blocks+(n-blocks)*(1-r)/(1+r),'risk ceiling millionths',int(total*10**6)+1)
