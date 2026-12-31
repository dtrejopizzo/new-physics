from fractions import Fraction as F
from itertools import product
from math import prod,isqrt
def experiment(e,alt,d):
    tab={}
    for j in (1,2):
        for s,L in ((0,F(1,100)),(j,F(99,100))):
            for a,b in product(range(2),repeat=2):
                W=L*F(1 if a==b else 19,40)
                p=[e*(s==1)/2,e*(a+(s==2 and alt==b))/2,e*b/2]
                for bits in product(range(2),repeat=3):
                    row=tab.setdefault(bits[:d],[0,0])
                    row[j-1]+=W*prod(t if bit else 1-t for t,bit in zip(p,bits))
    assert all(sum(v[i] for v in tab.values())==1 for i in (0,1))
    return {k:((a+b)/2,(a-b)/2) for k,(a,b) in tab.items()}
L=F(99,100);g=F(1,2);b=F(9,80);v=g*b
def quadratic(a,f,c,x,y):
    assert a>0 and a*c>f*f
    return (c*x*x-2*f*x*y+a*y*y)/(a*c-f*f)
def profile(e):
    tabs=[experiment(e,i,3) for i in (0,1,2)]
    f=e*v*(1-L/2-e*L/4);h=e*v*(L/2-e*L/4)
    k=e*g*L/8;m=e*e*L*b/4
    P=tabs[0][1,1,0][0];Q=tabs[0][1,0,1][0];R=e*e*L*v/4
    r=tabs[0][1,0,0][0]
    def point(t,s):
        def row(key):
            return tuple(t*x+s*y+(1-t-s)*z for x,y,z in zip(*(tab[key] for tab in tabs)))
        a,u=row((0,1,0));c,w=row((0,0,1));B,D=row((0,1,1))
        off=(2*h-f*(u/a+w/c))/(a+c-f*f*(1/a+1/c))
        J=sum(y*y/x for x,y in map(row,tabs[0]))+off**2*(a+c-f*f*(1/a+1/c))
        A=quadratic(a+r,f,c+r,k,0)
        C=quadratic(a+r,f,c+r,k*(1-e/2),m)+quadratic(P+B,R,Q+B,m,e*e*L*g/16)
        cross=k*((c+r)*k*(1-e/2)-f*m)/((a+r)*(c+r)-f*f)
        return J,A,C,cross
    return point
from functools import lru_cache
def up(x):
    return F(isqrt((x.numerator*10**24)//x.denominator)+1,10**12)
def certify(e):
    point=profile(e)
    J0=point(F(0),F(1))[0]
    @lru_cache(None)
    def mat(u,y):
        return point(u*(1-y),u*y)
    def value(y):
        J,A,C,X=mat(F(1),y)
        return J+8*(A*(1-y)+C*y+2*abs(X)*(up(y*(1-y))-F(1,10**12)))
    best,y=max((value(F(i,200)),F(i,200)) for i in range(201))
    assert mat(F(1),y)[3]>0
    cap=best+F(1,10000)
    def verify(a,b,c,d,depth):
        mid=min(d,max(c,F(1,2)))
        for u in (a,b):
            for w in (c,d):
                J,A,C,X=mat(u,w)
                bound=J+8*b*(max(A+(C-A)*c,A+(C-A)*d)+2*abs(X)*up(mid*(1-mid)))
                if bound>cap:
                    assert depth<32
                    if b-a>d-c:
                        return verify(a,(a+b)/2,c,d,depth+1)+verify((a+b)/2,b,c,d,depth+1)
                    return verify(a,b,c,(c+d)/2,depth+1)+verify(a,b,(c+d)/2,d,depth+1)
        return 1
    n=verify(F(0),F(1),F(0),F(1),0)
    assert best/J0>F(13,10)
    print(e,y,n,int(best*10**8),1+int(cap*10**8),int(best/J0*10**6),1+int(cap/J0*10**6))
for e in (F(2,5),F(9,10),F(1)):
    certify(e)
