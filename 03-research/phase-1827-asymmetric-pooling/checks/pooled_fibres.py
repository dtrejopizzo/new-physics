"""Exact Fock contractions. Complex numbers as pairs of fractions."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

def mul(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u

def conj(a):
    return a[0],-a[1]

def total(items):
    a=b=0
    for x,y in items:
        a+=x
        b+=y
    return a,b

eta=F(4,5)
c=eta**4/32
words=list(product(range(2),repeat=2))
subsets=[list(combinations(range(4),k)) for k in range(5)]

def remove(w,I,mode):
    occupied=[2*j+i+4*h for h,j in enumerate(w) for i in range(2)]
    yield from descend(occupied,I,mode,1)

def descend(occ,I,mode,s):
    if not I:
        yield tuple(occ),s
        return
    for j,a in enumerate(occ):
        if (a%4 if a<4 or mode!='swap' else (a+2)%4)==I[0]:
            yield from descend(occ[:j]+occ[j+1:],I[1:],mode,s*(-1)**(j+(mode=='flip' and a==4)))

def moments(mode,x,y):
    def rho(i,j):
        return (F(1,2),0) if i==j else (x/2,(i-j)*y/2)
    d={(w,I):dict(remove(w,I,mode)) for group in subsets for w in words for I in group}
    def entry(I,J):
        for w,v in product(words,repeat=2):
            a,b=d[w,I],d[v,J]
            t=sum(a[r]*b.get(r,0) for r in a)*(eta/2)**len(I)
            yield mul((t,0),mul(*(rho(i,j) for i,j in zip(w,v))))
    return {(I,J):total(entry(I,J)) for group in subsets for I,J in product(group,repeat=2)}

A,B=(0,1),(2,3)
top=(0,1,2,3)
for mode in ('same','flip','swap'):
    base=moments(mode,F(0),F(0))
    assert all(v==(0,0) for (i,j),v in base.items() if i!=j)
    probs=[sum((-1)**(len(j)-len(i))*base[j,j][0] for j,k in base if j==k and set(i)<=set(j))
           for group in subsets for i in group]
    assert sum(probs)==1 and min(probs)>=F(1,10000)
    for x,y in [(F(1),F(0)),(F(0),F(1)),(F(-3,5),F(4,5)),(F(1,3),F(-1,4))]:
        M=moments(mode,x,y)
        u=0 if mode=='flip' else x
        v=y if mode=='same' else 0
        q={'same':x*x+y*y,'flip':-x*x-y*y,'swap':x*x-y*y}[mode]
        assert M[top,top]==(c*(1+q),0)
        for (i,j),z in M.items():
            if len(i)<4:
                delta=(eta**2*u/4,-eta**2*v/4)
                expected={(A,B):delta,(B,A):conj(delta)}.get((i,j),(0,0))
                assert z==total([base[i,j],expected])
        for phase,s in [((1,0),u),((0,1),v)]:
            f={A:(1,0),B:phase,(0,3):phase,(1,2):(-1,0)}
            assert total(mul(conj(f[i]),mul(M[i,j],f[j])) for i,j in product(f,repeat=2))==(eta**2*(1+F(s,2)),0)
    print(mode,'minimum null mass',min(probs),'all moments and rotated coincidences OK')
assert 160000*c*c<27 and F(27,256)<F(1,8)
print('fourfold intercept',c)
