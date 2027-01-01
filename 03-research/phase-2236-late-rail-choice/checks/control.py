from fractions import Fraction as F
from math import comb
from pathlib import Path
# Exact complex rational amplitudes for selected settings.
def mul(a,b):
    x,y=a
    z,w=b
    return (x*z-y*w,x*w+y*z)
def corr(a,b):
    return mul((a[0],-a[1]),b)
circle=[(F(x),F(y)) for x,y in ((1,0),(0,1),(-1,0),(0,-1))]
circle.extend([(F(3,5),F(4,5)),(F(-5,13),F(12,13))])
one=circle[0]
for s in circle:
    for r in circle:
        a=[one,r,s,mul(s,r)]
        for j in (0,1):
            assert sum(corr(a[i],a[i+2])[j] for i in (0,1))/2==s[j]
            assert sum(corr(a[i],a[i+1])[j] for i in (0,2))/2==r[j]
        assert corr(a[1],a[2])==corr(r,s)
print('rational phase pairs',len(circle)**2)
for dim in (2,3):
    # Under rank dim the mean pairwise squared overlap is at least this.
    floor=F(4-dim,3*dim)
    e=F(9,100) if dim==2 else F(28,1000)
    assert (1-2*e)**2>1-floor
    print('dimension',dim,'corner error exceeds',e)
assert F(2**32,comb(32,16))<8
d=F(1,3)**32+F(1,10**15)
record=Path(__file__).resolve().parents[2]/'phase-2234-gated-phase-counts/experiments/control.txt'
# Expected endpoints copied for isolated replay, cross-check in the repository.
rows=[(2,333,708783,708805),(2,332,726133,726154),
      (3,333,707235,711669),(3,332,727536,727557)]
if record.is_file():
    found=[]
    for line in record.read_text().splitlines():
        if line.startswith('runs blocks'):
            layout,n=map(int,line.split()[2:4])
        if line.startswith('90 endpoints'):
            found.append((layout,n,*map(int,line.split()[-2:])))
    assert found==rows
for runs,n,l,u in rows:
    electrons=n*272
    delta=4*electrons*d/(1-d)
    assert delta<F(56,10**11)
    low=F(l,10**10)-delta
    high=F(u,10**10)+delta
    assert high<4*F(18929,10**9)
    print('runs blocks electrons',runs,n,electrons,'risk units 1e-12',low*10**12//1,high*10**12//1+1)
