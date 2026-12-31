from fractions import Fraction as F
from itertools import product
xs=[F(i,8) for i in range(-8,9)]
ys=[F(i,8) for i in range(8,17)]
seen=set()
for x,u,y in product(xs,xs,ys):
    if x==u:
        continue
    a,b,c=(x-u)*y,(x*x-u*u)*y,(x-u)*y*y
    assert ((b/a+a*a/c)/2,(b/a-a*a/c)/2,c/a)==(x,u,y)
    assert (a,b,c) not in seen
    seen.add((a,b,c))
print('distinct recovered triples',len(seen))
for k in range(1,1001):
    l=(k+1)//2
    assert 2*(l-1)<k<=2*l
print('Taylor cutoffs checked through k=1000')
def mul(a,b):
    x,y=a
    u,v=b
    return (x*u-y*v,x*v+y*u)
def conj(a):
    return a[0],-a[1]
def intensity(v):
    return sum(sum(s)**2 for s in zip(*v))
for j in range(1,65):
    z=(F(1-j*j,1+j*j),F(2*j,1+j*j))
    p=[conj(z),(1,0),z]
    g=[(1,2),(2,-3),(3,1)]
    assert intensity(map(mul,p,g))==intensity(map(mul,p,[conj(x) for x in reversed(g)]))
print('64 rational phase controls passed')
