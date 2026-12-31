from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
g=F(615,1000);h=F(96,100)*g;k=h*g
a,b,c=12000,18000,11000
assert 2*a+3*b+2*c==100000
def rem(n,l):return up(F(3*n+4,n**3))/l**2
err=up(4/(a*g**2)+1/(a*h**2)+3/(b*k**2))/2+2*rem(a,g)+rem(a,h)+3*rem(b,k)
v=F(9,10);H=105
# Residual variance (H-1)*.02^2. exp(x) <= 1/(1-x).
x=F(H-1,2500)
for n in [1,4,16,64]:
    W=(1+(4/v**2-1)/n)/(1-x)
    risk=(4*W/c+err**2)/g**2
    print(n,2*c*n,int(W*1000)+1,int(up(risk)*10**6)+1)
# Minimum l1 distance by adding signed row steps.
def distance(rows):
    goal=tuple(map(sum,zip(*rows)))
    seen={(0,)*len(goal)}
    for m in range(len(rows)+1):
        if goal in seen:return m
        seen|={tuple(x+s*y for x,y in zip(t,r)) for t in seen for r in rows for s in (-1,1)}
for h in range(1,12):
    assert distance([(1,)]*h)==h
    assert distance([((-1)**j,) for j in range(h)])==h%2
assert distance([(1,0),(-1,1),(0,-1)])==0
assert distance([(2,),(3,)])==2
print('24 shortest harmonic checks')
# Count each local pilot as an extra trial-equivalent, not bank particles.
for n in (1,3):
    c=11000//(1+n)
    assert 2*a+3*b+2*c*(1+n)==100000
    W=(1+(4/v**2-1)/n)/(1-x)
    print('combined',n,c,int(up((4*W/c+err**2)/g**2)*10**6)+1)
