from math import factorial
from fractions import Fraction as F
from itertools import product
def tv(d):
    assert sum(d)==0
    return sum(map(abs,d))/2
def law(b,x,y):
    return [-(1-b)*(x+y),x-b*(x+y),y-b*(x+y),b*(x+y)]
n=0
for i,j,k in product(range(13),repeat=3):
    b=F(i,12)
    x=F(j,12)*(1-b)
    y=F(k,12)*(1-b)
    assert tv(law(b,x,-y))==max(x,y)
    assert tv(law(b,x,x))==2*x*max(b,1-b)
    n+=1
print('signed-law controls',n)
# A common scalar floor and two rank-one positive axis alternatives
for i,j,k in product(range(9),repeat=3):
    b=F(i,8)
    x=F(j,8)*(1-b)
    y=F(k,8)*(1-b)
    def probs(u,v):
        p,q=b+u,b+v
        return [(1-p)*(1-q),p*(1-q),(1-p)*q,p*q]
    assert [u-v for u,v in zip(probs(x,0),probs(0,y))]==law(b,x,-y)
print('direct probability controls',9**3)
s=F(8,10)*F(67,1000)
g,h=F(95,10000),F(96,10000)
l,u=F(72,100)*F(8,10)*F(106,10000),F(72,100)*F(8,10)*F(11,1000)
assert 2*h<4*l and 4*u<4*g*(1-s)
assert 4*g*(1-s)>F(359,10000)
print('synchronous upper',2*h,'partner bounds',4*l,4*u,'staggered lower',4*g*(1-s))
eps=F(1,1000)
thr=F(95,10000)
gain=2*g*(1-s)
def bern(n,t,p):
    assert 0<t and 0<p<F(1,2)
    return n*t*t/(2*(p*(1-p)+t/3))
assert 2*F(1264,10000)+eps<F(254,1000)
assert 2*F(162,1000)+eps<=F(325,1000)
bounds=[bern(36000,thr-eps,F(301,1000)),2*36000*(F(3,10)-eps-F(28,100))**2,
        bern(36000,gain-thr-eps,F(254,1000)),2*36000*(F(28,100)-F(254,1000))**2,
        bern(24000,F(3,5)*gain-eps,F(325,1000))]
for x in bounds:
    print('exponent lower',x*1000//1,'/1000')
assert min(bounds)>5
assert sum(F(5**j,1)/factorial(j) for j in range(12))>100
