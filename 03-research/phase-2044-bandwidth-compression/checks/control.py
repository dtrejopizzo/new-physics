from fractions import Fraction as F
from math import factorial,isqrt
# Seven-dimensional compression of multiplication on eight equally weighted nodes.
x=[F(i,7) for i in range(8)]
def dot(a,b): return sum(u*v for u,v in zip(a,b))/8
def mul(a): return [u*v for u,v in zip(a,x)]
basis=[]
v=[F(1)]*8
for i in range(7):
    for u in basis:
        c=dot(v,u)/dot(u,u)
        v=[a-c*b for a,b in zip(v,u)]
    assert dot(v,v)>0
    basis.append(v)
    v=mul(v)
v=basis[0]
for j in range(15):
    gap=sum(t**j for t in x)/8-dot(v,basis[0])
    assert gap==0 if j<14 else gap>0
    w=mul(v)
    v=[sum(dot(w,u)*u[i]/dot(u,u) for u in basis) for i in range(8)]
print('moments 0..13 exact, degree 14 gap',gap)
for n in range(4,9):
    e=F(4,4**n*factorial(n))
    a=F(720,226)*e**2
    upper=isqrt(100000*a*10**18//1)+1
    print(n,e,'TV below',upper,'/ 10^9','shots for TV 1/2 at least',-(-1//(4*a)))
    if n==7: assert upper<27400 and 100000*a*3**14<F(1,100)
