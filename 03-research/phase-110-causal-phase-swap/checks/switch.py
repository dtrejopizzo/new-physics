"""All margins in aperture units, using rational envelopes only."""
from fractions import Fraction as F
from math import factorial
lam=F(24,25)
eps=F(1,500)
assert sum(F(16**j,factorial(j)) for j in range(20))>10**6
tail=1/(6*9*2**3*F(15,16)**2)+F(1,10**6)
branch=lam*(1-2*tail)
assert branch>F(95,100)
assert 18*F(22,7)<57
assert 5*57+10**3/2<800
p,R=F(4,5),F(1,9)
assert R**2< F(1,72)
z=F(219,1000)
assert (p*R)**2+(1-p)**2<z**2
null=z+2*eps
alt=p*R+(1-p)*branch-2*eps
cut=F(248,1000)
m,n=25000,75000
assert m+n==100000
gap=min(cut-null,alt-cut)
assert m*gap**2/2>7
assert sum(F(7**j,factorial(j)) for j in range(15))>1000
root=F(74,10000)
bias=F(57,10000)
assert root**2>F(4,n) and bias**2>8*eps**2
upper=(root+bias)**2
D=1-lam
lower=4/(100000*D**2/(1-D**2/72)+288*10)
assert upper<F(172,10**6) and lower>F(1310,10**6)
print("branch lower",branch,"null upper",null,"alternative lower",alt)
print("minimum score gap",gap,"estimation upper",upper,"discard lower",lower)
