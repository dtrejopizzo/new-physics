from fractions import Fraction as F
from itertools import product,combinations
from math import comb
eta,b=F(4,5),F(16,25)
w=eta**2/2
s=eta-eta**2/2
# Slots with n electrons in the early rail, h early and l late detections
def binom(n,k):return comb(n,k)*eta**k*(1-eta)**(n-k)
mass=[F(0)]*3
for n in range(3):
    for h in range(n+1):
        for l in range(3-n):
            mass[0 if h!=1 else 1+l]+=F(comb(2,n),4)*binom(n,h)*binom(2-n,l)
assert mass==[1-s,s-w,w]
edge={ij:F(0) for ij in combinations(range(3),2)}
for slots in product(range(3),repeat=3):
    active=[i for i,x in enumerate(slots) if x]
    pairs=list(combinations(active,2))
    for i,j in pairs:
        if slots[i]==slots[j]==2:
            edge[i,j]+=mass[slots[0]]*mass[slots[1]]*mass[slots[2]]/len(pairs)
p=w*w*(1-2*s/3)
assert set(edge.values())=={p}
# Ordered input modes iA,iB,jA,jB. Rows are balanced output ports A+, A-, B+, B-.
U=[[1,0,1,0],[1,0,-1,0],[0,1,0,1],[0,1,0,-1]]
def minor(i,j,k,l):return F(U[i][k]*U[j][l]-U[i][l]*U[j][k],2)
for i,j in product((0,1),(2,3)):
    x,y=minor(i,j,0,3),minor(i,j,1,2)
    assert abs(x)==abs(y)==F(1,2)
    assert x*y==F(-(-1)**(i+j),4)
    assert minor(i,j,0,2)==minor(i,j,1,3)==0
S=w*w*b*b*((1-w)/4+w/(2+b))
J=w*w*b*b*((1-w)/2+w/(2+b))
G=p*b*b/2
assert G> S and G<J and G/4<S
print('flag masses',*mass,'pair probability per edge',p)
print('separate, routed, joint',S,G,J)
print('leading reduction ppm floor',int((1-S/G)*10**6))
print('required squared overlap factor',S/G)
print('normalized zero drift risk',F(4,3)/G)
