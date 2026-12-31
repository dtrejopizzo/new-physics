from itertools import product,permutations
from collections import Counter
from math import comb
def loads(order):
    counts=Counter()
    for bits in product(range(2),repeat=8):
        typ=[[],[]]
        for i,g in enumerate(order):
            typ[g].append((bits[i],1-bits[i-1]))
        l,r=typ
        key=tuple(l.count(x) for x in product(range(2),repeat=2))+(r.count((0,0)),r.count((1,1)))
        counts[key]+=16
    for k,v in counts.items():
        a,b,c,d,e,f=k
        size=comb(4,a)*comb(4-a,b)*comb(4-a-b,c)*comb(4,e)*comb(4-e,f)*2**(4-e-f)
        if v>size: print(order,k,v,size)
for order in sorted(set(permutations((0,1)*4))):
    if order==min(order[i:]+order[:i] for i in range(8)):
        print("start",order)
        loads(order)
# Independent full occupation enumeration
from itertools import combinations
from fractions import Fraction as F
types=(0,0,0,1,0,1,1,1)
load=Counter()
for left in permutations(range(4)):
    for right in permutations(range(4,8)):
        it=[iter(left),iter(right)]
        p=[next(it[i]) for i in types]
        for y in range(16):
            a=[2*j+(0 if j<4 else (y>>(j-4))&1) for j in p]
            b=[j^1 for j in a[1:]+a[:1]]
            assert len(set(a+b))==16
            for word in product(*zip(a,b)):
                load[sum(1<<j for j in word)]+=1
hist=Counter()
for word in combinations(range(16),8):
    mask=sum(1<<j for j in word)
    v=load[mask]
    assert v<=576
    hist[v]+=1
    if len({j//2 for j in word})==8:
        assert v==(576 if mask&255 in (85,170) else 0)
assert sum(hist.values())==12870
print("load numerator /576 and multiplicity",sorted(hist.items()))
for mask in range(256):
    assert sum((-1)**(bin(mask&s).count("1")) for s in range(256))==256*(mask==0)
print("sign orthogonality OK")
r=(F(1,9*134**9)+F(1,2**80))*19/1249
print("projected risk transfer upper x1e18",-(-64*16*25000*r*10**18//1))
