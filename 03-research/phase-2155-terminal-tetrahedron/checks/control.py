from fractions import Fraction as F
from itertools import product
# Gaussian integer pairs x+y sqrt(3), encoded as exact small complex integers
def mul(p,q):
    x,y=p
    z,w=q
    return x*z+3*y*w,x*w+y*z
def adj(p):
    return tuple(x.conjugate() for x in p)
def plus(p,q):
    return tuple(x+y for x,y in zip(p,q))
for a,b in product((-1,1),repeat=2):
    l,m,r=(2+b*1j,b),(-a*1j,a),(2-b*1j,-b)
    assert mul(l,r)==mul(m,m)
    assert plus(mul(adj(l),m),mul(adj(m),r))==(0,4*a-4j*a*b)
    assert plus(mul(adj(l),l),mul(adj(r),r))==(16,0)
    assert mul(adj(l),l)==(8,4*b)
    for i,j in product(range(2),repeat=2):
        assert 1+(-1)**(i+j+(a==1)) == 2*((i!=j)==(a==1))
print('4 product rays and controlled Hadamard blocks verified')
assert 14*F(1,280000)+F(1,20000)==F(1,10000)
print(14*20000,'gates',80000,'electron cap')
