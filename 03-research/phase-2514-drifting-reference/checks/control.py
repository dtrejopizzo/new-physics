from fractions import Fraction as F
from itertools import product
def point(t):
    return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def mul(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u
def norm(a):
    return sum(x*x for x in a)
def avg(v):
    return tuple(sum(x)/len(v) for x in zip(*v))
def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))
pts=[point(F(i,3)) for i in range(-2,3)]
count=0
for v in product(pts,repeat=4):
    a=avg(v)
    b=avg([mul(p,p) for p in v])
    assert norm(sub(b,mul(a,a)))<=(1-norm(a))**2
    # 1-|segment| <= 4(1-|full|), segment first two
    x,y=norm(avg(v[:2])),norm(a)
    diff=16*y-9-x
    assert diff<=0 or diff**2<=36*x
    count+=1
for i in range(1,21):
    p=point(F(i,21))
    a=avg([(F(1),F(0)),p])
    b=avg([(F(1),F(0)),mul(p,p)])
    assert mul(a,a)==tuple(x*(1+p[0])/2 for x in p)
    assert b==tuple(x*p[0] for x in p)
    assert mul(p,p)!=(1,0)
print('Empirical paths',count,'two-step examples',20)
