from fractions import Fraction as F
from math import comb
def q(s):return F(str(s))
b=q(.054); j=1-b; C=b*j
s=u=q(.096716); w=q(.008572); a=w/2
t=s/(2*C); A0=1+(j-b)*t
def score(f):
    z=(f-b)/C
    A=A0+u*z
    D=A*A-t*t
    assert A>t
    return A,D,a/(C*A),-s*w*z/(2*C*D)
def ratio(f):
    A,D,h,g=score(f)
    return g/h
for k in range(256):
    A,D,h,g=score(F(k,255))
    x,y=F(3,5),F(-4,5)
    l=h*x+g*y
    assert (A*(h*h+g*g)+t*(2*g*l-y*(h*h+g*g)))*(A+t*y)-(A*l+t*g)**2==D*(h*y-g*x)**2
assert len({ratio(F(k,255)) for k in range(256)})==256
assert len({ratio(F(k,8)) for k in range(9)})==9
print('eight ports: equal 9, dyadic 256')
# Antipodal axis (1,r) normalized. Average the two reciprocal denominators.
def loss(f,r):
    A,D,h,g=score(f)
    return 2*C*D*A*(h*r-g)**2/(A*A+D*r*r)
for n in [8,32,128,512]:
    bins=[[],[]]
    for k in range(n+1):
        f=F(k,n)
        bins[int(f>b)].append((f,comb(n,k)*b**k*j**(n-k)))
    totals=[F(0),F(0)]
    for group in bins:
        m=sum(f*p for f,p in group)/sum(p for f,p in group)
        # Round selected slope to keep integers small.
        r=F(round(ratio(m)*10**9),10**9)
        for f,p in group:
            for i,z in enumerate((0,r)):
                totals[i]+=int(p*loss(f,z)*10**19)
    assert totals[1]+n+1<totals[0]
    print('n and lower n times losses in trillionths',n,*(v*n//10**7 for v in totals))
