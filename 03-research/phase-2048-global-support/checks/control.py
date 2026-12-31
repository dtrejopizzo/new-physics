from fractions import Fraction as F
from math import factorial as fac, comb
pi=F(3141592653589793,10**15)
def atan(q,n):
    return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
assert pi<16*atan(5,16)-4*atan(239,5)<16*atan(5,15)-4*atan(239,6)<pi+F(1,10**15)
# K=integral e(t)cos(xt)dt, keeping 12 terms of each factor.
def mom(j):
    return F(2,j+1) if j%2==0 else F(0)
K=[(-1)**i*sum((-1)**j*(pi/2)**(2*j)*mom(2*i+2*j)/fac(2*j) for j in range(12))/fac(2*i) for i in range(12)]
err=2*(F(1,2*10**15)+F(8,5)**24/fac(24)+F(2,fac(24)))
assert err<F(1,10**13)
def absolute_moment(n):
    return sum(2*c*(F(1,2*i+n+1)-F(1,2*i+n+3)) for i,c in enumerate(K))
def cosine(j):
    return sum(F((-1)**i,fac(2*i))*absolute_moment(2*i+j) for i in range(12))
a,b=absolute_moment(0),absolute_moment(2)
c,d=cosine(0),cosine(2)
det=7*(b*c-a*d)
pref=F(72,100)*F(15,32)/(2*pi)
print('half-contrast lower approximation in millionths',pref*det*F(173205,100000)*10**6//4)
B=7*b-a
D=7*d-c
p0=F(8,10)*F(67,1000)+pref*(a*a+c*c+F(3,4)*(B*B+D*D))/4
extra=pref*F(173206,100000)*(a*B+c*D)/4
print('ref and additional cosine times 1e6',p0*10**6//1,extra*10**6//1)
assert all(abs(x)<3 for x in (a,b,c,d))
assert B*a+D*c>0 and 0<det<2
l,h=F(173205,100000),F(173206,100000)
assert l*l<3<h*h
pad=F(1,10**8)
A=2*(p0-F(8,10)*F(67,1000))
# Work in scaled integers after constructing response polynomials.
import math
Q=10**10
def rounded(x):return F(round(x*Q),Q)
r=F(8660254038,Q)
assert (r-1/F(Q))**2<F(3,4)<(r+1/F(Q))**2
u=[rounded((-1)**i*absolute_moment(2*i)/fac(2*i)) if not j else 0 for i in range(9) for j in range(2)][:-1]
v=[rounded(r*(7*(-1)**(i//2)*absolute_moment(i+2)/fac(i)-x)) if not i%2 else 0 for i,x in enumerate(u)]
def flip(x):
    return [(-1)**i*sum(comb(j,i)*x[j] for j in range(i,len(x))) for i in range(len(x))]
assert F(324068,10**6)<(2*extra*l/h-pad)/(A+pad+2*extra*l/h-pad)
assert (2*extra+pad)/(A-pad+2*extra+pad)<F(324072,10**6)
u=u[::2];v=v[::2]
for z in (u,v):
    assert sum(map(abs,z))<5 and sum(i*abs(x) for i,x in enumerate(z))<5
def response(z,axis):
    return {(i,0) if not axis else (0,i):a for i,a in enumerate(flip(z) if axis else z)}
U=[response(u,i) for i in range(2)]
W=[response(v,i) for i in range(2)]
def combine(a,b,scale=1):
    return {k:a.get(k,0)+scale*b.get(k,0) for k in a.keys()|b.keys()}
def prod(a,b):
    c={}
    for (i,j),x in a.items():
        for (l,m),y in b.items():
            k=i+l,j+m
            c[k]=c.get(k,0)+x*y
    return c
polys=[]
for i,j in [(0,0),(1,1),(0,1)]:
    X=prod(combine(U[i],W[i]),combine(U[j],W[j]))
    Y=combine(prod(U[i],W[j]),prod(W[i],U[j]))
    polys.extend([X,combine({k:F(324070,10**6)*x for k,x in X.items()},Y,-1)])
polys.append(combine(prod(W[0],U[1]),prod(U[0],W[1]),-1))
def control(z,i,j):
    return F(9,10)*pref*sum(x*F(comb(i,a)*comb(j,b),comb(16,a+b)*comb(a+b,a)) for (a,b),x in z.items() if a<=i and b<=j)
coeff=[[control(z,0,0) for z in polys]]
from math import isqrt
class I:
    __slots__=('a','b')
    def __init__(s,a,b=None):s.a=a;s.b=a if b is None else b
    def __add__(s,o):return I(s.a+o.a,s.b+o.b)
    def __neg__(s):return I(-s.b,-s.a)
    def __sub__(s,o):return I(s.a-o.b,s.b-o.a)
    def __mul__(s,o):
        a,b,c,d=s.a*o.a,s.a*o.b,s.b*o.a,s.b*o.b
        return I(min(a,b,c,d)//Q,-(-max(a,b,c,d)//Q))
    def __truediv__(s,o):
        assert o.a>0
        return s*I(Q*Q//o.b,-(-Q*Q//o.a))
    def sq(s):
        return I((0 if s.a<=0<=s.b else min(s.a*s.a,s.b*s.b))//Q,-(-max(s.a*s.a,s.b*s.b)//Q))
    def root(s):
        assert s.a>=0
        return I(isqrt(Q*s.a),isqrt(Q*s.b)+1)
def box(pair):
    return I(math.floor(pair[0]*Q)-50000,math.ceil(pair[1]*Q)+50000)
ep=[[box((z,z)) for z in coeff[0]]]

one=I(Q)
k=I(3240680000,3240720000)
def phase(t):
    u=t.sq()
    sin=t*(one-u/I(6*Q)*(one-u/I(20*Q)*(one-u/I(42*Q)*(one-u/I(72*Q)*I(Q-Q//100,Q)))))
    a=u/I(2*Q)*(one-u/I(12*Q)*(one-u/I(30*Q)*(one-u/I(56*Q)*I(Q-Q//100,Q))))
    l=one-k*a
    return a/l,sin/l.sq(),sin/l,(one-(one-k)*a)/l.sq()
def rows(data,phase):
    a,b,c,d=phase
    return [(x+y*a,y*b,z+w*a,w*b,e+f*a,f*b,g*c,g*d) for x,y,z,w,e,f,g in data]
def inspect(p1,p2,sgn):
    lo=hi=rlo=rhi=0
    for n in range(800):
        a,b,c,d,e,f,g,h=rows(ep,phase(I(n*Q//1000,(n+1)*Q//1000)))[0]
        P=I(p1*Q//1000,p2*Q//1000)
        S=I(sgn*Q)
        x=S*b-P*a;y=S*d-P*c;z=P*e-S*f;H=S*h-P*g
        delta=(x-y)/I(2*Q)
        R=(delta.sq()+H.sq()).root()
        L=(x+y)/I(2*Q)+R
        r=z/L
        D=delta/R/I(2*Q)
        lo=min(lo,D.a);hi=max(hi,D.b);rlo=min(rlo,r.a);rhi=max(rhi,r.b)
        if sgn==-1:assert ((I(Q//2)+D)*a-(I(Q//2)-D)*c).a>Q//100
        assert L.a>0 and (x+y).b<=0
        assert any(-300*Q<=D.a*1000 and D.b*1000<=w*Q and 0<=r.a and 1000*r.b<=u*Q for w,u in boxes)
    return [v*1000//Q for v in (lo,hi,rlo,rhi)]
from math import isqrt
def grid(d,r,N):
 # units d,r /1000
 A=(500+d)*10**6+(500-d)*r*r;B=(500-d)*10**6+(500+d)*r*r
 R=r*10**6;D=N*N;T=20*D*D
 def pts(i):
    l=i*i;h=(i+1)**2
    z=l if l+h<D else h
    for q in (l,h):
        t=z*z+q*(D-2*z)
        for a in (T-20*D*q,T-20*D*q-5*t):
            for b in (20*D*q,20*D*q+4*t):
                yield a,b,A*a*a+B*b*b-2*R*a*b
 P=[set(pts(i)) for i in range(N)]
 C=10**9*T*T
 L=[-999]*N;H=[999]*N
 for i in range(N):
    for j in range(i,N):
        J=list(range(max(0,j-i-1),min(N,j-i+1)))+list(range(i+j,min(N,i+j+2)))
        lo=min(L[k] for k in J);hi=max(H[k] for k in J)
        for a,b,s in P[i]:
            for x,y,t in P[j]:
                u=1000*(A*a*x+B*b*y-R*(a*y+b*x))
                v=10**6*(s+t-C)
                if C*lo*lo-2*u*lo+v<=0 and C*hi*hi-2*u*hi+v<=0:continue
                w=u*u-C*v
                if w<0:return ('negative',i,j,J)
                z=isqrt(w)
                lo=max(lo,-((z-u)//C));hi=min(hi,(z+u)//C)
                if lo>hi:return ('empty',i,j,J,lo,hi)
        for k in J:
            L[k]=max(L[k],lo);H[k]=min(H[k],hi)
            if L[k]>H[k]:return ("conflict",i,j,k,L[k],H[k])
 return L,H

boxes=[(0,450),(230,280),(240,180)]
from functools import lru_cache
@lru_cache(None)
def limits(d,r):
    L,H=grid(d,r,100)
    assert len(L)==len(H)==100
    return L,H
def certify(a,b,r):
    L,H=limits(a,r)
    J,K=limits(b,r)
    if all(max(l,j)<=min(h,k) for l,h,j,k in zip(L,H,J,K)):
        print('certified',a,b,r)
        return
    assert b-a>1
    m=(a+b)//2
    certify(a,m,r)
    certify(m,b,r)
for w,u in boxes:
    for r in (0,u):certify(-300,w,r)
for sign,end in [(-1,19),(1,27)]:
    print('orientation',sign,'through',end)
    for p in range(3,end):
        print(p,inspect(p,p+1,sign))
