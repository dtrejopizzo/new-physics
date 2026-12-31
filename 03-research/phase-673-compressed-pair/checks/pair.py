from fractions import Fraction as F
from itertools import product
u=[(-1,2)]+[(1,0)]*7
def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c
def conj(x):
    return x[0],-x[1]
def scale(x,b):
    return x[0]*b,x[1]*b
V=[[scale(u[i^x],(-1)**bin(i&z).count('1')) for i in range(8)]
   for x,z in product(range(8),repeat=2)]
cols=[[mul(v[i],v[j]) for v in V] for i,j in product(range(8),repeat=2)]
for a,b in product(range(64),repeat=2):
    i,j=divmod(a,8)
    k,l=divmod(b,8)
    pairs=[mul(x,conj(y)) for x,y in zip(cols[a],cols[b])]
    assert sum(t[1] for t in pairs)==0
    assert sum(t[0] for t in pairs)==128*((i==k and j==l)+(i==l and j==k))
B=2304
assert 24*B<2**16
P=F(B,3)-F(2,9)*(1-F(-1,2)**B)
r=60+56*P/B
for v in (F(1),F(19,20),F(9,10)):
    ratio=F(43,42)*(F(1,4)+126**2/((r-4)*v*v))/(F(1,4)+F(126**2,56))
    bound={F(1):77,F(19,20):86,F(9,10):95}[v]
    assert ratio<F(bound,100)
    print('visibility',v,'risk ratio <',F(bound,100))
print('4096 matrix entries OK, controlled pulse cap',3*96*95//2+96)
