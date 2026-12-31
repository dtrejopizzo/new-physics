from fractions import Fraction as F
from itertools import combinations
# Twice each one-particle row, exact Gaussian integers below 100.
U=[[1,s,1,s] for s in (1,-1)]+[[1,-1j*s,-1,1j*s] for s in (1,-1)]
def ip(v,w):
    return sum(x.conjugate()*y for x,y in zip(v,w))
for i in range(4):
    for j in range(4):
        assert ip(U[i],U[j])==4*(i==j)
total=F(0)
mass=F(0)
for i,j in combinations(range(4),2):
    v=[(U[i][a]*U[j][b]-U[i][b]*U[j][a]).conjugate() for a in (0,1) for b in (2,3)]
    p=F(int(ip(v,v).real),64)
    mass+=p
    assert p==(F(3,16) if i<2<=j else F(1,8))
    for axis in (0,1):
        w=[sum(v[m^b]*((1j if m&b else -1j) if axis else 1) for b in (1,2)) for m in range(4)]
        z=ip(v,w)
        assert z.imag==0 and z.real==int(z.real)
        h=F(int(z.real),64)
        assert h==(F((-1)**(j if axis else i),4) if i<2<=j else 0)
        total+=h*h/p
assert mass==1 and total==F(8,3)
n,s=50000,150
ideal=(F(n,n+s)+1-F(1,s))/2+total/4
k=F(94,100)
clean=k+total*k*k/4+k*(1-k)/2
loaded=clean+F(16,1000)*(F(5,3)-clean)
print('pair, ideal lower, loaded upper',total,ideal,loaded)
assert ideal>F(166,100) and loaded<F(156,100)
