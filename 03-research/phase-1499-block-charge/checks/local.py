from fractions import Fraction as F
from itertools import combinations,product
from math import comb,prod
def neighbors(row):
    for i,v in enumerate(row):
        if v!=1: continue
        for j,w in enumerate(row):
            if w==0:
                out=list(row)
                out[i],out[j]=0,1
                yield tuple(out)
def test(n,r,t):
    # For each right input word trace bath and match left word after one/two swaps.
    K=n*n//4
    sums=[F(0),F(0)]
    for S in combinations(range(n),n//2):
        options=[]
        for i in range(n):
            s=int(i in S)
            b=int(i<r)
            # unequal occupations either retain input or jump to empty/double pair
            options.append([(s,F(1))] if s==b else [(s,t),(2+s,1-t)])
        for choice in product(*options):
            row=tuple(a for a,p in choice)
            weight=prod(p for a,p in choice)/comb(n,n//2)
            for v in neighbors(row):
                for k,targets in enumerate(((v,),neighbors(v))):
                    for z in targets:
                        factor=weight
                        for i,(a,b) in enumerate(zip(row,z)):
                            if a!=b and a!=int(i<r):factor/=t
                        factor*=t**(sum(a!=b for a,b in zip(row,z))//2)
                        sums[k]+=factor
    var=K*(n*t*(1-t)/2+(1-t)**2*F(r*(n-r),n*(n-1)))
    assert sums==[t*K,var+(t*K)**2],(n,r,t,sums,var)
for n in (2,4,6):
    for r in range(n+1):
        for t in (F(2,5),F(399,1000)):test(n,r,t)
print('exchange moments passed')
assert F(2,5)**2*F('.992')>F('.398')**2
def bound(L):
    return 3+25*F('.602')**2/(4*(4*L-1))
print('three apertures',bound(3))
assert bound(3)<F('3.21')<F('3.27')
