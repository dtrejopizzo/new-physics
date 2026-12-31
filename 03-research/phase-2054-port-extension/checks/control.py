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

assert b*c-a*d>F(55,1000)
for orientation,lo,hi in [(1,53,55),(-1,55,57)]:
    terms=[]
    for j in range(2,8):
        m0=absolute_moment(2*j);m1=absolute_moment(2*j+2)
        assert max(abs(m0),abs(m1))<4
        num=m0*d-m1*c if orientation==1 else m1*a-m0*b
        assert abs(num/(a*d-b*c))<2
        t=orientation*(-1)**j*num/((a*d-b*c)*fac(2*j))
        terms.append((j,t))
    margin=F(1,10**6)
    low=sum(min(t,(j-1)*t) for j,t in terms)-margin
    high=sum(max(t,(j-1)*t) for j,t in terms)+margin
    lip=sum(abs(t)*(j-1)*(j-2)/2 for j,t in terms)+margin
    print('scaled shape bounds',low*10**7//1,1+high*10**7//1,1+lip*10**7//1)
    assert F(lo,1000)<low<high<F(hi,1000) and lip<F(2,1000)
assert 2*640*64/F(fac(16))+sum(F(j*j,10**9) for j in range(2,8))<margin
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
def ii(n):return I(n*Q//1000)
half=ii(500);two=ii(2000)
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def times(a,x):return a[0]*x,a[1]*x
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def sq(a):return a[0].sq()+a[1].sq()
def test(D,r,t,H):
    a=(half+D).root();b=(half-D).root();h=two*a*b
    f=(a,r*b);g=(-r*a,-b)
    v=(two*D+h*t,r*t)
    w=(-r,two*D*t-h)
    denom=v[0]-w[1]*t
    A=I(530000000,550000000);B=I(550000000,570000000)
    J=I(-20000000,20000000)
    def val(h):
        q=h.sq();y=q*(one-q)
        return plus(times(v,one-q-A*y),times(w,q+B*y))
    z=val(H);zz=val(one-H)
    zp=plus(z,zz);zm=plus(z,times(zz,-one))
    slack=denom-half*(sq(zp)/(one-r)+sq(zm)/(one+r))
    if slack.a<=0:return False
    pluscoef=times(mul(zp,(a,b)),half/(one-r))
    minuscoef=times(mul(zm,(a,-b)),half/(one+r))
    c1=plus(pluscoef,minuscoef);c2=plus(pluscoef,times(minuscoef,-one))
    def check(l,u):
        x=I(l,u)
        y=one-x
        # endpoint deviations divided by x
        da=-x-A*x*y*(one+x)
        db=x+B*x*y*(one+x)
        ea=(two-x)*(one-A*y.sq())
        eb=(two-x)*(-one+B*y.sq())
        s=plus(times(f,da),times(g,db))
        p=plus(times(f,ea),times(g,eb))
        # inverse C, C^-1 (f,g)=(a,-ib)
        loss=-two*(a*s[0]-b*p[1])-x*(sq(s)+sq(p)+two*r*(p[0]*s[0]+p[1]*s[1]))/(one-r.sq())
        def residual(H,c1,c2):
            k=one-H.sq()-(H-x).sq()
            ma=(two*H-x)*(one+A*k+J*ii(250))
            mb=(two*H-x)*(-one-B*k+J*ii(250))
            return sq(plus(plus(times(v,ma),times(w,mb)),times(plus(mul(c1,s),mul(c2,p)),-one)))
        if loss.a>0 and all((loss*slack-two*x*z).a>0 for z in (residual(H,c1,c2),residual(one-H,c2,c1))):return True
        if u-l<Q//1000:return False
        m=(l+u)//2
        return check(l,m) and check(m,u)
    return check(0,Q//2)
def run(l,u,i,j,r):
    D=I(l*Q//10000,u*Q//10000)
    H=I(i*Q//10000,j*Q//10000)
    t=ii(max(150,420-(l+u)//20))
    if test(D,r,t,H):return 1
    if max(u-l,j-i)<6:raise ValueError(l,u,i,j,r.a,t.a)
    if j-i>u-l:
        m=(i+j)//2
        return run(l,u,i,m,r)+run(l,u,m,j,r)
    m=(l+u)//2
    return run(l,m,i,j,r)+run(m,u,i,j,r)
for r in (0,250):
 print('r',r,run(-2700,2250,2500,5000,ii(r)))

for sign in (-1,1):
    for n in range(800):
        aa,bb,cc,dd,ee,ff,gg,hh=rows(ep,phase(I(n*Q//1000,(n+1)*Q//1000)))[0]
        S=ii(sign*1000);P=ii(17)
        x=S*bb-P*aa;y=S*dd-P*cc;z=P*ee-S*ff;H=S*hh-P*gg
        delta=(x-y)*half
        R=(delta.sq()+H.sq()).root()
        L=(x+y)*half+R
        r=z/L;D=delta/R*half
        assert (x+y).b<0 and L.a>0 and 0<=r.a<=r.b<=Q//4
        assert -270*Q<=D.a*1000<=D.b*1000<=225*Q
print('both signs, .017, 1600 slabs')
