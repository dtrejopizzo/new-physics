from fractions import Fraction as F
from itertools import product
G=[F(i,2) for i in (1,1,1,-1)]
def action(op,x):
    out=0
    amp=1
    for j,c in enumerate(op):
        bit=(x>>(1-j))&1
        if c in 'ZY': amp*=1-2*bit
        if c=='Y': amp*=1j
        out=2*out+(bit^(c in 'XY'))
    return out,amp
for op in ('XZ','ZX','YY','XX','XY','YX','XI','YI','ZI','IX','IY','IZ'):
    # Four times the expectation, Gaussian integers only.
    val=sum(int(2*G[x])*int(2*G[action(op,x)[0]])*action(op,x)[1] for x in range(4))
    assert val==(4 if op in ('XZ','ZX','YY') else 0)
print('12 Pauli moments exact')
for i,j in product(range(-12,13),repeat=2):
    def unit(k): return F(2*k*12,144+k*k),F(144-k*k,144+k*k)
    x,z=unit(i)
    y,w=unit(j)
    assert abs(x*w)+abs(y*z)<=1
print('625 rational product controls')
assert F(7,5)**2<2 and F(7,40)-F(1,100)==F(165,1000)
assert 100000*F(2,100)**2/2==20
print('finite-shot margins exact')
