from fractions import Fraction as F
from math import comb,isqrt
from itertools import product
q=F(96,625)
v=F(2,5)
I=q*F(1,25)*F(25,49)
def moment(k):
    return F(comb(k,k//2),2**k) if k%2==0 else F(0)
J=K=mass=F(0)
for n in range(6):
    for signs in product((-1,1),repeat=n):
        a=[F(1)]
        for x in signs:
            a=[j+v*x*k for j,k in zip(a+[0],[0]+a)]
        D=sum(x*moment(i) for i,x in enumerate(a))
        B=v*sum(x*moment(i+1) for i,x in enumerate(a))/D
        w=comb(5,n)*q**n*(1-q)**(5-n)*D/2**n
        mass+=w
        J+=w*4*B**2
        K+=w*4*B**2*(1-B**2)
assert mass==1
scale=q/(1+5*q)
price=I/2
assert scale*J>price
per=max(I/4,scale*J/2)
def upper(N):
    f=(N+12)*per/(16+(N+12)*per)
    s=10**12
    r=F(isqrt(int(f*s*s))+1,s)
    assert r*r>f
    return scale*(J-K*(1-r)/2)/price
print('aligned ratio ppm floor',int(scale*J/price*10**6))
print('paid ratio ppm ceiling',int(upper(100000)*10**6)+1)

assert upper(100000)<1
lo,hi=100000,200000
assert upper(hi)>1
while hi-lo>1:
    mid=(lo+hi)//2
    if upper(mid)<1: lo=mid
    else: hi=mid
print('excluded through',lo)
assert upper(lo)<1<=upper(hi)
