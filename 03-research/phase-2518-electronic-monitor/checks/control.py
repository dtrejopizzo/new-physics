from fractions import Fraction as F
from itertools import product
def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):
    return (a[0],-a[1])
def phase(t):
    return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def average(a,b):
    return tuple((2*x+y)/3 for x,y in zip(a,b))
def norm(x):
    return mul(x,conj(x))[0]
count=0
for t in range(1,51):
    x=phase(F(t,53))
    u=average((1,0),x)
    v=average((1,0),mul(x,x))
    for i in range(1,6):
        g,h=phase(F(i,7)),phase(F(t+i,9))
        g=tuple(y*F(i,6) for y in g)
        h=tuple(y*F(1,3) for y in h)
        a,b,c=mul(g,u),mul(h,u),mul(mul(g,h),v)
        assert mul(mul(a,b),conj(c))==tuple(norm(g)*norm(h)*y for y in mul(mul(u,u),conj(v)))
        count+=1
for m in range(5):
    counts={sum(bits) for bits in product((0,1),repeat=m)}
    assert (4 in {i-j for i in counts for j in counts})==(m==4)
print('Offset checks',count,'single-pass charges 0 through 4 OK')
