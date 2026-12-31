from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
# Test fixture: diagonal background 1/4, equal signal response 1/4.
def diag(p):
    a=F(1,4)+(1-p)/4
    b=F(1,4)+p/4
    both=a*b-p*(1-p)/16
    return (1-a-b+both,a-both,b-both,both)
for n in (16,64,256,1024):
    N=n*n
    for w in (F(1,2),F(1,8),F(1,n)):
        h=F(1,32*n); p=h/w; q=p+h
        ratio=p*(1-p)/(q*(1-q))
        assert (1-w)**2<=ratio<=1
        assert ratio*q*(1-q)==p*(1-p)
        d=sum((x-y)**2 for x,y in zip(diag(p),diag(q)))
        assert d==h*h/8 and min(diag(q))>=F(1,8)
        # One-particle block coherence modulus at most 1/16.
        assert q<=F(1,16) and q*(1-q)/16<=F(1,256)
        assert N*d/(4*F(1,16))<F(1,16)
        assert h/(p+q+2*up(p*q))>=w/6
    print(N,"three matched pairs","diagonal HS squared",d)
# Sign average of a row with real leakage for each target.
for j in range(4):
    c=[2,-3,5,7]
    t=[11,-1,4,9]
    y=[]
    for s in (-1,1):
        v=c.copy()
        if j:v[0],v[j]=v[j],-v[0]
        v[0]*=s
        y.append(s*sum(a*b for a,b in zip(v,t)))
    assert sum(y)==2*t[0]*c[j]
print("four signed routing identities")
