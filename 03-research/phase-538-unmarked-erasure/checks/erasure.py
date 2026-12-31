from math import comb
from fractions import Fraction as F
def cuts(m):
    atoms=[comb(m,j)*501**j*499**(m-j) for j in range(m+1)]
    z=0
    for j in range(m,-1,-1):
        budget=24*1000**m-10000*z
        if 10000*atoms[j]>budget:
            return j+1,65536*budget//(10000*atoms[j])
        z+=atoms[j]
    raise AssertionError
for m in range(130):
    k,u=cuts(m)
    l,v=cuts(m+1)
    for seed in (0,u,v,65535):
        assert 0<=(l-(seed<v))-(k-(seed<u))<=1
lam=F(1,32)
G=F(10013,10000)
for q in (F(7,8),F(1,8)):
    assert lam/G<1<(lam+(1-lam)/q)/G
s=F(16,25)**2*F(9,10)
assert 2*s<1
err=F(25,10**6)
tv=130*s*12*err
assert 2*F(5,1000)+tv<F(244,10000)
print('adjacent cuts checked',130)
print('two-world TV upper',tv)
print('safe availability upper under selective losses',F(1,100)+tv)
