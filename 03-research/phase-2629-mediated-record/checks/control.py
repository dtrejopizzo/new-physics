from itertools import combinations,product
from math import comb
# Occupation order first mode low bit. B=i gamma_0 gamma_1.
def Z(i):return i,1-2*(i&1)
def B(i):return i^3,1j*(1-2*(i&1))
for u,v,i in product(range(2),range(2),range(4)):
    j,t=i,1
    for f in [Z]*u+[B]*v+[Z]*u+[B]*v:
        j,a=f(j)
        t*=a
    assert j==i and t==(-1)**(u*v)
for s in (4,6,8,10):
    d=s+1
    def phase(x):return (-1)**sum(x[i]*x[i+1] for i in range(1,d,2))
    rows=set()
    for j in range(1,d):
        for A in combinations([i for i in range(d) if i!=j],s//2):
            h=tuple(0 if i==j else 1 if i in A else -1 for i in range(d))
            rows.add(h)
            signs=[]
            for t in (0,1):
                x=[int(z==1) if z else t for z in h]
                y=[int(z==-1) if z else t for z in h]
                signs.append(phase(x)*phase(y))
            assert signs[0]==-signs[1]
    assert len(rows)==s*comb(s,s//2)
    for j in range(2,d):
        e=tuple(int(i==j)-int(i==1) for i in range(d))
        assert any(tuple(x-y for x,y in zip(h,e)) in rows for h in rows)
    assert all(abs(sum(h[1:]))==1 for h in rows)
    print('slots',d,'cancelled oriented rows',len(rows),'capture exponent',2*d)
from fractions import Fraction as F
def swap(i):return [0,2,1,3][i],-1 if i==3 else 1
for u,v,i in product(range(2),range(2),range(4)):
    j,t=i,1
    for f in [Z]*u+[swap]*v+[Z]*u+[swap]*v:
        j,a=f(j)
        t*=a
    odd=int(i in (1,2))
    assert i==j and t==(-1)**(u*v*odd)
    assert sum((-1)**(r*(1+odd)) for r in range(2))==2*odd
for p in (F(1,2),F(3,4),F(99,100)):
    odd=p*p+(1-p)**2
    assert odd>=F(1,2)
    print('occupation',p,'odd weight',odd)
