"""Exact finite CAR control of the continuum event identity."""
from fractions import Fraction as F
def add(*terms):
    return [[sum(c*m[i][j] for c,m in terms) for j in range(8)] for i in range(8)]
def tr(a):return list(zip(*a))
def mul(a,b):return [[sum(x*y for x,y in zip(r,c)) for c in tr(b)] for r in a]
def trace(a):return sum(a[i][i] for i in range(8))
def destroy(k):
    a=[[0]*8 for _ in range(8)]
    for i in range(8):
        if (i>>k)&1:a[i^(1<<k)][i]=(-1)**bin(i%(1<<k)).count('1')
    return a
x,y,z=map(destroy,range(3))
nx=mul(tr(x),x)
def density(a,b,c,h):
    # Independent x and a paired yz block with <y* z*>=h.
    m=[[F(0)]*8 for _ in range(8)]
    d=b*c+h*h
    assert (1-b-c+d)*d>=h*h and min(b-d,c-d,d,1-b-c+d)>=0
    for i,w in enumerate((1-a,a)):
        for j,v in enumerate((1-b-c+d,b-d,c-d,d)):m[i+2*j][i+2*j]=w*v
        m[i][i+6]=m[i+6][i]=w*h
    assert trace(m)==1 and trace(mul(m,mul(tr(y),tr(z))))==h
    return m
count=0
for h in [F(0),F(1,40),F(1,20)]:
    a,b,c=F(2,5),F(1,3),F(1,4)
    t,u=F(1,5),F(1,6)
    diff=add((1,density(a+t/2,b-u/2,c,h)),(-1,density(a-t/2,b+u/2,c,h)))
    base=t*(1-b)+u*a
    L=t*(1-c-b)+u*a
    for k in range(-10,11):
        w=F(k,100)
        r,s=(1-w*w)/(1+w*w),2*w/(1+w*w)
        mode=add((r,y),(-s,tr(z)))
        event=mul(nx,mul(mode,tr(mode)))
        gain=trace(mul(diff,event))-base
        assert gain==2*t*h*r*s-L*s*s
        if k==1:assert (gain>0)==(h>0)
        count+=1
print(count,'exact three-mode CAR event checks including zero and reversed angles')
