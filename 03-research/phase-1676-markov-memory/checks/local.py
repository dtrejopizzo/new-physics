from fractions import Fraction as F
from itertools import product
for p in map(F,['0','1/100','1/4','1/2']):
    mean=cut=F(0)
    for s in product((1,-1),repeat=8):
        j=sum(a!=b for a,b in zip(s,s[1:]))
        w=p**j*(1-p)**(7-j)/2
        mean+=w*(-1)**s.count(-1)
        cut+=w*(s[0]!=s[2])
        if s[0]!=s[2]:
            t=s[:1]+(-s[1],)+s[2:]
            assert j==sum(a!=b for a,b in zip(t,t[1:]))
    assert mean==(1-2*p)**4 and cut==2*p*(1-p)
    print(p,mean,cut)
