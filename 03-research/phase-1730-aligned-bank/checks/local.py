from fractions import Fraction as F
from itertools import product
def H(k):
    return F(8,27*k**3)/(1-F(1,k*k))**2
t=F(99,100)*F(94,100)*(1-H(4))
a=F(94,100)*(H(18)+F(1,10**7))+F(6,100000)
floor=t*t/(t-t*t/4+2*a)
assert floor>F(1204,1000)
print('matched lower millionths',floor*10**6//1)
tau=F(94000,99994)
target=F(1627232,10**6)
n=100000
def ceiling(k):return 2*tau*F(n-2*k,n)**2
k=0
term=total=1
while ceiling(k+1)>=target:
    term=term*(n-k)//(k+1)
    k+=1
    total+=term
assert ceiling(k)>=target>ceiling(k+1)
bits=n-(2*total).bit_length()
assert bits>=78000
print('radius',k,'strict negative log2 fraction exceeds',bits)
assert F(15751,10000)+(2*tau-F(15751,10000))*F(4,10)**2<target
for g in range(1,7):
    N=2*g
    # swap all pair members and rotate the group index
    assert {(h%g,j) for h in range(g) for j in (0,1)}==set(product(range(g),range(2)))
    assert sum(sum(x)**2 for x in product((-1,1),repeat=N))==N*2**N
    assert sum(s*t for s,t in product((-1,1),repeat=2))==0
print('sign second moments through 12 inputs')
