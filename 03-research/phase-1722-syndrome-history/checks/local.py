from fractions import Fraction as F
from itertools import product
d,T=27,50000
assert F(1,192)+F(1,576)==F(1,144)
r=F(1,2)
assert r*r==36*F(1,144)
p=T*r**d/(3*(1-r))
assert 1-2*p>F(999,1000)
print('logical failure upper per bit',p,'coherence lower',1-2*p)
print('data and check bits',6*d,6*(d-1),'layer units at zero overhead',96*24)
# Exhaust all two-round width-three histories. Group by observed differences.
classes={}
for e in product(range(2),repeat=8):
    a,b=e[:3],e[3:6]
    f=e[6:]
    syn=tuple(t[i]^t[i+1]^f[i] for t in (a,b) for i in range(2))
    net=tuple(i^j for i,j in zip(a,b))
    classes.setdefault(syn,[]).append((sum(e),net))
bad=0
for rows in classes.values():
    _,cor=min(rows)
    for w,x in rows:
        residue={i^j for i,j in zip(x,cor)}
        assert len(residue)==1
        if 1 in residue:
            assert w>=2
            bad+=1
print('small histories',sum(map(len,classes.values())),'failures',bad)
