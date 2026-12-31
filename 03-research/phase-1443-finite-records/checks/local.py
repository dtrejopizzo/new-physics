from fractions import Fraction as F
from itertools import permutations
a=[F(i,10) for i in [7,9,11,13]]
eps=F(1,10**32)
delta=F(1,10**80)
D=F(5,10**40)
assert D*D>=20*delta
b=min(abs(2/(x+y)-(1/x+1/y)/2) for x,y in permutations(a,2))
r=72*eps/((1-6*eps)*b)
E=21*D/(eps*b)+2*r
assert 6*E<(F(1,8)-10*D)/2
assert F(3,10)+7*eps<F(31,100)*(1-3*eps)
print('commutator ratio upper in millionths',-(-6*E*10**6/(F(1,8)-10*D)//1))
I=(1,0,0,1)
G=[(1,2,0,1),(1,0,2,1),(1,-2,0,1),(1,0,-2,1)]
def mul(x,y):
    return tuple(sum(x[2*i+k]*y[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
words=[(I,None)]
for n in range(1,8):
    words=[(mul(w,g),i) for w,last in words for i,g in enumerate(G) if last is None or abs(i-last)!=2]
    m=3**n+2
    assert all(tuple(x%m for x in w)!=I for w,i in words)
    print(n,m,len(words))
