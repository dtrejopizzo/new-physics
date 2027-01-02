from fractions import Fraction as F
from itertools import product
# A selected orbital set is represented by retained indices 0..3,
# and measured pairs (4,8), (5,9), (6,10), (7,11).
left=[[],list(range(12,16)),[0,1],[2,3,4,5],[16,17],list(range(18,22))]
right=[[],list(range(22,26)),[6,7],[8,9,10,11],[26,27],list(range(28,32))]
for eta in [F(1,1000),F(1,100),F(1,5),F(1,2),F(1)]:
    u=1-eta
    table={}
    for l,r in product(left,right):
        occ=l+r
        for bits in product([0,1],repeat=len(occ)):
            S={i for i,b in zip(occ,bits) if b}
            if any(i>=12 for i in S): continue
            if any((i in S)==(i+4 in S) for i in range(4,8)): continue
            keep=tuple(sorted(i for i in S if i<4))
            table[keep]=table.get(keep,0)+eta**len(S)*u**(len(occ)-len(S))
    A=1+u*u+2*u**4
    D=1+4*u*u
    for t in [1,eta,eta/100]:
        p=sum(v*t**(4-len(k)) for k,v in table.items())
        assert p==eta**4*(A*t**4+(1+D)*t*t*(eta+u*t)**2)
        assert table[0,1]==eta**6 and table[2,3]==eta**6*D
        assert all(not v or set(k)<={0,1} or set(k)<={2,3} for k,v in table.items())
    print("eta",eta,"filtered success",p/36,"pair fraction",eta**6*(1+D)*(eta/100)**2/p)
