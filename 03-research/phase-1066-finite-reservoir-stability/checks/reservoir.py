# Exact vacuum compression of two orthogonal output rows on three modes.
# Inputs 0 and 1 may be filled, input 2 is vacuum.
from fractions import Fraction as F
from itertools import product
v=(F(1,3),F(2,3),F(2,3))
w=(F(2,3),F(1,3),-F(2,3))
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
assert dot(v,w)==0 and dot(v,v)==dot(w,w)==1
t=dot(v[:2],v[:2])
q=dot(w[:2],w[:2])
p=(v[0]*w[1]-v[1]*w[0])**2
assert p!=t*q
# Occupied inputs 0 and 1. Exact occupied output pair law via minors.
z=(F(2,3),-F(2,3),F(1,3))
assert dot(v,z)==dot(w,z)==0 and dot(z,z)==1
rows=(v,w,z)
probs=[1-t-q+p,q-p,t-p,p]
for a,b in product((0,1),repeat=2):
    c=2-a-b
    selected=[r for r,i in zip(rows,(a,b,c)) if i==1]
    exact=0 if c>1 else (selected[0][0]*selected[1][1]-selected[0][1]*selected[1][0])**2
    assert exact==probs[2*a+b]
print('vacuum compression',*(str(x) for x in probs))
for N in range(1,9):
    for D in range(3*N,3*N+30):
        G=3**D
        C=1000*N*(D+1)*G
        # vacancy-only remainder and single mixed and diagonal cross costs
        assert 4*N*G*(1+4*D)<=C
        assert (16*N+8*N+3*N)*G*(2*D)<=C
        assert 2*C+4*C*C<=8*C*C
        assert sum(D**i for i in range(D+1))<=2*D**D
print('small dimension coefficient checks passed')
