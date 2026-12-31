from itertools import product
from fractions import Fraction as F
# Pauli labels (memory x,z, bath x,z). Forward CZ after quarter rotation.
def w(a,b,c,d):
    return a,b^d,d,c^a
def comm(v,u):
    return sum(v[i]*u[i^1] for i in range(4))%2==0
V=list(product(range(2),repeat=4))
Z=(0,0,0,1)
axes=[Z,(0,0,1,0),(0,1,0,1)]
for v in V:
    assert comm(w(*v),Z)==comm(v,axes[1])
    assert comm(w(*v),axes[1])==comm(v,axes[2])
kept=[v for v in V if all(comm(v,u) for u in axes)]
assert kept==[(0,0,0,0),(0,1,0,0)]
print(kept)
t=F(1,1000)
assert 8*t+100*t*t<1
print(8*t+100*t*t)
