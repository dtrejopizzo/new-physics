from fractions import Fraction as F
from itertools import product
# Bloch vector of the first qubit, spectator traced and randomized
lam=nu=F(9,10)
gain=lam*nu*F(89,100)**2/4
floor=F(16,100)
assert gain>floor
n=2400
K=12000
risk=(F(15,n)+F(3,K))/(4*floor**2)
assert risk<F(64,1000)
assert (15*n+K)*(1+F(22,28)+F(1,4))<100000
# Pauli action on two-bit computational basis: word sends |j> to i^p |k>
words=list(product('IXYZ',repeat=2))
def action(w,j):
    p=0
    for i,s in enumerate(w):
        b=(j>>i)&1
        if s=='Y': p+=1+2*b
        if s=='Z': p+=2*b
        if s in 'XY': j^=1<<i
    return j,p%4
def anti(v,w):
    return sum(x!=y and 'I' not in (x,y) for x,y in zip(v,w))%2
for c in words[1:]:
    a=next(w for w in words if anti(c,w))
    # B=i A C. Check i[B,A]=2C
    for j in range(4):
        k,p=action(c,j)
        l,q=action(a,j)
        l,r=action(c,l)
        l,s=action(a,l)
        assert l==k and (q+r+s-p)%4==2
    spectator=[w for w in words if not anti(w,c) and not anti(w,a)]
    kept=[v for v in words if all(not anti(w,v) for w in spectator)]
    assert len(spectator)==len(kept)==4
print('15 Pauli frames; gain lower millionths',int(gain*10**6),'risk ceiling millionths',int(risk*10**6)+1)
# Rational pointer amplitudes squared for both signs, including cross terms
for a in [-1,1]:
    for x in [-1,1]:
        assert (1+a*x*lam)/2 in (F(1,20),F(19,20))
