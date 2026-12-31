from collections import Counter
from fractions import Fraction as F
pairs=[(r,s,(r^s)&1,(r^s)>>1) for r in range(4) for s in range(4)]
assert set(Counter((i,j) for r,s,i,j in pairs).values())=={4}
for side in (0,1):
    assert len(Counter((t[side],t[2+side]) for t in pairs))==8
    assert set(Counter((t[side],t[2+side]) for t in pairs).values())=={2}
for a in range(21):
    for b in range(21):
        x,y=F(a-10,10),F(b-10,10)
        weights={(i,j):(1+i*x)*(1+j*y)/4 for i in (-1,1) for j in (-1,1)}
        assert min(weights.values())>=0 and sum(weights.values())==1
        assert sum(i*w for (i,j),w in weights.items())==x
        assert sum(j*w for (i,j),w in weights.items())==y
        assert (x+y)**2<=2*(x*x+y*y)
assert F(970-8-40,1000)==F(922,1000)
assert 20000*F(4,100)**2/2==16
assert 20000*F(4,1000)*2==160
print('16 key states, 441 signed mixtures and audit margins matched')
