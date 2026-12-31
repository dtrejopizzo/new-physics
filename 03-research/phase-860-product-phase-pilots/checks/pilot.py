from fractions import Fraction as F
c=F(10,11)
d=(1+3*c/4)/2
L=(1+F(702352223,708495360))/2
m=5769
f=F(100000,16*m)
B=f*((7*d/c**2-8*(2*L-1)**2)/L**2-1)/2+100000*(1-L)**2/(4*L**2)
C=f*(F(3,2)+F(50,152)+(1+d/2)/(c*L)**2)
u=f/(8*32*(c*L)**2)
s=F('0.054')
assert F('0.96')*s*s*64*m/42>24
assert 42/(64*F(m))<F('0.011')**2
extra=F('0.006')+6400000/F('2.7')**24+F('0.9')*(2*s)**2
from math import isqrt
scale=10**24
for k in range(1,10):
    p=[1]
    for i in range(16):
        v=[0]*(len(p)+192)
        for j,t in enumerate(p):
            for b in (range(192) if i<k else (0,192)):
                v[j+b]+=t
        p=v
    mass=192**k*2**(16-k)
    assert sum(p)==mass
    n=sum(isqrt(x*y*scale**2) for x,y in zip(p,p[1:]))
    upper=100000*(1-F(n,scale*mass)**2)
    lower=100000*(1-F(n+len(p),scale*mass)**2)
    print(k,'alignment scaled x 10^6',int(lower*10**6),(upper*10**6).__ceil__())
    if k==1: assert lower>34
    if k==3:
        h=-B-32*u-upper
        assert h>0
        total=C+(12-2*c*c*(2*L-1)**2)*u+9*u*u/h+extra
        print('scaled total upper millionths',(total*10**6).__ceil__())
        assert total<F('3.94')
assert F(100000,1+16*192**2)>F('0.169')
assert 100000*(F(22,7)/3073)**2<F('0.106')
