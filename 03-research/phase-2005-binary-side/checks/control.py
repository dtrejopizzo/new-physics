from fractions import Fraction as Q
from itertools import combinations
# Real X,Z coordinates. Each centered square is scalar.
blocks=list(combinations(range(6),2))
axes=[(1,0),(0,1),(-1,0),(0,-1)]
u=[tuple(Q(sum(axes[j%4][a] for j,B in enumerate(blocks) if i in B),5)
         for a in range(2)) for i in range(6)]
mean=[sum(x[a] for x in u)/6 for a in range(2)]
energy=sum((x[a]-mean[a])**2 for x in u for a in range(2))/6
assert 0<energy<=Q(4,10)
assert any(x[0]*y[1]!=x[1]*y[0] for x in u for y in u)
print('conditional energy',energy)
for L,s in ((4,8),(16,32),(128,256)):
    q=s*s
    assert q**8>=2*q**3 and q**4>=19*q
    assert 1+Q(1,s)+2*(1+Q(1,q))<=6
    assert L*L<=q**32
    cap=Q(1,L)+Q(3,s)
    assert cap<1-Q(1,q)
    print(L,q,cap,1-Q(1,q))
