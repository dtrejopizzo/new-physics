from fractions import Fraction as F
from collections import defaultdict
from math import isqrt
r=F(1,9)
x=r*r
odd=r*(3+x)/(1-x)**2
even=x*(5-x)/(1-x)**2
s=F(1+isqrt(int(even*10**16)),10**8)
assert s*s>=even
upper=2-F(3,4)*(1-odd-s/2)
print('series',odd,even,'trace upper millionths',1+int(upper*10**6))
assert upper<F(1627232,10**6)
D={(0,0):1}
for m in range(1,41):
    B=defaultdict(int)
    for (u,t),p in D.items():
        for a in (-1,1):
            for b in (-1,1):
                B[u+a,t+b]+=p*(2 if a==b else 1)
    D=B
    assert sum(D.values())==6**m
    retained=sum(F(p*t*t*(p-D[u,-t])**2,(p+D[u,-t])**2) for (u,t),p in D.items())/(m*6**m)
    assert retained<=odd+s/2
    if m in (1,2,5,20,40):print(m,'folded fraction millionths',int(retained*10**6))
# Minus occupation distribution from the six rows in 1731.
w={(0,0):1,(1,1):1,(1,0):3,(0,1):3}
assert sum(v*a for (a,b),v in w.items())==sum(v*b for (a,b),v in w.items())==4
assert w[1,1]==1 and sum(v*(a-b)**2 for (a,b),v in w.items())==6
print('joint occupation 1/8, spin difference variance 3/4')
