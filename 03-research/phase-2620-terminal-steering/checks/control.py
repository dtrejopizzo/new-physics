from fractions import Fraction as F
from math import comb,isqrt
q,v=F(96,625),F(2,5)
D=1-v*v/2
a=v*v*(F(1,2)-3*v*v/8)/D
b=v*v*(F(1,2)-v*v/8)/D
p=6*q**2*(1-q)**2*D/2
price=q/98
def root(x):
    n=10**15
    l=F(isqrt(int(x*n*n)),n)
    assert l*l<=x<(l+F(1,n))**2
    return l,l+F(1,n)
def info(x):
    l,h=root(1-x*x)
    return 4*(1-h),4*(1-l)
factor=q*q*p/(1+5*q)/price
gain=factor*(info(b)[0]-info(a)[1])
# Uniform reference by conditioning on all reverse signs
def moment(i):
    return F(comb(i,i//2),2**i) if i%2==0 else F(0)
total=mass=F(0)
for n in range(6):
    for r in range(n+1):
        poly=[F(1)]
        for t in [v]*r+[-v]*(n-r):
            poly=[x+t*y for x,y in zip(poly+[0],[0]+poly)]
        d=sum(x*moment(i) for i,x in enumerate(poly))
        c=v*sum(x*moment(i+1) for i,x in enumerate(poly))/d
        w=comb(5,n)*comb(n,r)*q**n*(1-q)**(5-n)*d/2**n
        total+=w*info(c)[1]
        mass+=w
assert mass==1 and b>a>0 and gain>0
upper=q*total/(1+5*q)/price+factor*(info(b)[1]-info(a)[0])
print('axes',a,b)
print('gain relative to price ppm floor',int(10**6*gain))
print('modified uniform ratio ppm ceiling',int(10**6*upper)+1)
assert upper<1
