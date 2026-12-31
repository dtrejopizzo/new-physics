from fractions import Fraction as F
from itertools import product
# Ordered modes u1,u2,r1,r2. Omit common sqrt(2) normalization.
def a(x,i):
    return (x^(1<<i),(-1)**bin(x%(1<<i)).count('1')) if x>>i&1 else (0,0)
v={9:1,6:-1}
w={3:1,12:1}
trials=0
for i,j in product(range(16),repeat=2):
    if j<i or bin(i).count('1')!=bin(j).count('1'): continue
    for z in (1,1j):
        if i==j and z==1j: continue
        def T(x,y):
            return z if (x,y)==(i,j) else z.conjugate() if (x,y)==(j,i) else 0
        def comm(x,y,k):
            b,t=a(y,k)
            return t*T(x,b)-sum(a(l,k)[1]*T(l,y) for l in range(16) if a(l,k)[0]==x)
        lhs=sum(v[x]*w[y]*T(x,y) for x in v for y in w)
        rhs=-sum((1-2*k)*sum(w[y]*comm(8>>k,y,k) for y in w)+comm(0,8>>k,1-k).conjugate() for k in (0,1))
        assert lhs==rhs
        trials+=1
cost=F(72,11)
gamma=F(10,121)
assert gamma==F(8,11)**2/2-F(2,11)
assert 2*gamma/cost**2==F(5,1296)
cap=1-2/(cost-gamma/2)
assert cap==F(545,787)<F(25,36)
print('Hermitian basis',trials,'slope bound',192*F(1296,5),'mean cap',cap)
