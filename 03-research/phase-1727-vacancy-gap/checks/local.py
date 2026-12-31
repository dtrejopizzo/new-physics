from fractions import Fraction as F
from itertools import product
for i in range(4):
    labels={}
    for z in product(range(2),repeat=4):
        key=sum(z),z[2]+z[3],z[1]+z[3]
        v=z[i]-z[3-i],z[i]*(1-z[3-i])
        assert labels.setdefault(key,v)==v
# Two signals and one ancillary site. t=8/9 gives rational root ratios
# within each type. Use squared lower comparison for mixed entries.
groups=((0,1),(2,3),(4,))
words=[tuple(i for i in r if i>=0) for r in product(*[(-1,)+g for g in groups])]
H=[[0 if i==j else i+j+1 for j in range(5)] for i in range(5)]
for t in (F(1,10),F(8,9),F(94000,99994)):
    e=t*(1-t)/2
    def prob(r):
        p=F(1)
        for g in groups:p*=t/len(g) if set(g)&set(r) else 1-t
        return p
    assert sum(map(prob,words))==1
    tot=0
    for i,j in product(range(5),repeat=2):
        if i==j:continue
        w=0
        for a in words:
            if j not in a or i in a:continue
            b=tuple(sorted((set(a)-{j})|{i}))
            if b in words:w+=min(prob(a),prob(b))
        assert w>=e
        tot+=w*H[i][j]**2
    assert tot>=e*sum(x*x for row in H for x in row)
    assert e/16-16*e/2048>=e**2/4096
    gap=(e**2/4096)**2/(144*256*(8*13**8)**2)
    assert 0<gap<2*t
    print('t',t,'extra loss per input at least',gap)
