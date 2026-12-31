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
def cap(row,s,t):
    a,b,c,d,e,f,g,h=row
    x=(a*s+b*t).b;y=(c*s+d*t).b
    real=e*s+f*t
    norm=real.sq()+(g*s+h*t).sq()
    z=norm.root().b
    if z<=max(x,y):M=max(0,x,y)
    else:M=max(0,-((x*y-z*z)//(2*z-x-y)))
    if real.b<=0 or 100*real.b**2<=81*Q*norm.a:return M
    return -(-M*1017**2//10**6)
def polygon(data,end,orientation):
    l=0 if end else -max(cap(row,-one,I(0)) for row in data)
    r=max(cap(row,one,I(0)) for row in data)
    slopes=sorted(set(list(range(-34,-14))+[-500,-300,-200,-150,-120,-100,-85,-75,-65,-55,-50,-45,-40,-35,-30,-25,-20,-15,-10,-5,0,5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,90,100,120,150,200,300,500]))
    hull=[]
    for i in slopes:
        s=I(i*Q//1000)
        y=1000*max(cap(row,s,t) for row in data for t in (orientation,))
        if i>0:r=min(r,F(y,i))
        while hull:
            j,z,w=hull[-1]
            a=F(y-z,i-j)
            if a>w:break
            hull.pop()
        hull.append((i,y,a if hull else F(l)))
    pts=[]
    for i,y,a in hull:
        if a>=r:break
        pts.append((a,F(y-i*a,1000)))
        last=i,y
    pts.append((F(r),F(last[1]-last[0]*r,1000)))
    assert all(y>=0 for x,y in pts)
    return [(int(x//1),int(math.ceil(y))+1) for x,y in pts]+[(int(math.ceil(x)),int(math.ceil(y))+1) for x,y in pts if x.denominator!=1]
def score(a,d,b,e):
    k=Q*54//1000;j=Q-k
    u=a+b
    h=k*j-k*u
    assert min(h+a*Q,h+b*Q,k+u,j-u)>0
    v=d+e
    return (j*v*v//(j-u)+k*v*v//(k+u)+(Q*d-k*v)**2//(h+Q*a)+(Q*e-k*v)**2//(h+Q*b)+4)
def hull(pts):
    top=[]
    for x,y in sorted(set(pts)):
        if top and top[-1][0]==x:top.pop()
        while len(top)>1:
            a,b=top[-2];c,d=top[-1]
            if (d-b)*(x-c)>(c-a)*(y-d):break
            top.pop()
        top.append((x,y))
    return [(top[0][0],0)]+top+[(top[-1][0],0)]
def intersect(P,R,i,j,L,sign):
    # integer vertices and all edge crossings of the product
    A=[1000*d-i*t for t,d in P]
    B=[1000*d-j*t for t,d in R]
    best=0
    for k,(a,d) in enumerate(P):
        for l,(b,e) in enumerate(R):
            if A[k]+B[l]<=L:best=max(best,score(a,d,b,sign*e))
    for C,D,P,R in [(A,B,P,R),(B,A,R,P)]:
        for k,(a,d) in enumerate(P):
            for l,(b,e) in enumerate(R):
                r=L-C[k]-D[l]
                delta=D[l-1]-D[l]
                if min(0,delta)<r<max(0,delta):
                    x,y=R[l-1]
                    X=b+(x-b)*r//delta
                    Y=e+(y-e)*r//delta
                    best=max(best,*(score(a,d,X+u,sign*(Y+v)) for u in (0,1) for v in (0,1)))
    return best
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

boxes=[(140,420),(160,400),(180,340),(0,450),(230,280),(240,180)]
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
def joint(row,p,s):
    a,b,c,d,e,f,g,h=row
    P=I(p*Q//1000)
    x=s*b-P*a;y=s*d-P*c;z=P*e-s*f;H=s*h-P*g
    delta=(x-y)/I(2*Q)
    R=(delta.sq()+H.sq()).root()
    L=(x+y)/I(2*Q)+R
    if L.a<=0 or R.a<=0 or (x+y).b>0:return None
    r=z/L;D=delta/R/I(2*Q)
    if any(-300*Q<=D.a*1000 and D.b*1000<=w*Q and 0<=r.a and 1000*r.b<=u*Q for w,u in boxes):return 1000*L.b
def check(i):
    row=rows(ep,phase(I(i*Q//1000,(i+1)*Q//1000)))[0]
    polys={t:hull(polygon([row],True,I(t*Q))) for t in (1,-1)}
    ans=[]
    for first,second in [(1,1),(-1,-1),(1,-1)]:
        P,R=polys[first],polys[second]
        sign=first*second
        best=max(score(a,d,b,sign*e) for a,d in P for b,e in R)

        if sign==1:
            slopes=([25,25,25,25,24,24,23,23,22,22,22,21,21,21,21,21] if first==1 else
                    [25,25,25,24,23,22,22,21,21,20,20,20,19,19,18,18])
            for j in (slopes[i//50],):
                L=joint(row,j,I(first*Q))
                if L is not None:
                    val=intersect(P,R,j,j,L,sign)
                    best=min(best,val)
        ans.append(best)
    return max(ans)

vals=[check(i) for i in range(800)]
def integral(i,k):
    a=F(i,800);b=F(i+1,800)
    if not k:return b-a
    return sum((-1)**j*(k*(pi if j%2 else pi+F(1,10**15)))**(2*j)*(b**(2*j+1)-a**(2*j+1))/fac(2*j+1) for j in range(21))
moments=[sum(F(v,Q**2)*integral(i,k) for i,v in enumerate(vals)) for k in range(4)]
for j in range(0,101,10):
    c=F(j,1000)
    J=sum(x*y for x,y in zip(moments,[1+c*c,1+2*c,2*c,c*c]))/(1+c*c)
    price=F(987,100)/F(4,5)**2*(1+9*c*c)/(1+c*c)
    floor=1/(100000*J+price)
    print('c thousandths',j,'J upper billionths',1+J*10**9//1,'risk lower millionths',floor*10**6//1)
    if j==0:assert floor>F(6673,10**6)
    if j==40:
        assert J<F(1339608,10**9) and floor>F(6685,10**6)
        assert F(6669,6685)<1-F(23,10000)
    if j==40:
        assert floor>F(6691,10**6)
        assert F(6669,6691)<1-F(32,10000)
