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
N=400
D=N*N
def beta(q):return q*(6*D-q)
for i in range(N):
    a=i*i; A=(i+1)**2
    for j in range(i,N):
        b=j*j; B=(j+1)**2
        low=min(a*(D-a),A*(D-A))+min(b*(D-b),B*(D-B))
        if 334<=i+j<=464 and not(i<40 and j>=360):
            assert 10*((D-a)*(D-b)*25*D*D+beta(A)*beta(B))<=27*25*D*D*low
        if j-i<=65 and j>=40 and i<360:
            assert 10*((D-a)*beta(B)+(D-b)*beta(A))<=27*5*D*low
print('clock products <= 2.7 times total defect')
def fixed(n):return I(n*Q//1000)
for n in range(25):
    if n==0:minimum=2*Q
    a,b,c,d,e,f,g,h=rows(ep,phase(I(n*Q//1000,(n+1)*Q//1000)))[0]
    P=fixed(17)
    x=-b-P*a;y=-d-P*c;z=f+P*e;H=h+P*g
    delta=(x-y)/fixed(2000)
    R=(delta.sq()+H.sq()).root()
    L=(x+y)/fixed(2000)+R
    r=z/L
    assert 230*Q<=1000*r.a<=1000*r.b<=234*Q and (delta/R/fixed(2000)).a>=-21*Q//1000
    assert (delta/R/fixed(2000)).b<=21*Q//1000 and L.a>0 and H.a>0
    Z=(z.sq()+H.sq()).root()
    assert (z/Z).b<Q//5
    for k,M in [(fixed(1000),fixed(710)/fixed(100000)),(fixed(1100),fixed(645)/fixed(100000))]:
        assert (M-x).a>0 and (M*k.sq()-y).a>0 and ((M-x)*(M*k.sq()-y)-(Z-M*k).sq()).a>0
    assert L.a>Q*138//10000 and 2*710*100<1380*110
    q=F(92,100)**2
    assert (1-q)**2+F(121,100)*(q*(6-q)/5)**2<1
    assert F(8,10)+F(15,10)*F(23,100)>F(234,1000)**2/12+F(21,1000)*F(22,100)+F(27,10)*(F(42,1000)+F(234,1000)*(F(1234,1000)**2+F(42,1000)))
    for w in [fixed(470),fixed(480),fixed(490)]:
        for zz in [fixed(120),fixed(140),fixed(160)]:
            u=one-w;l=fixed(2000)*u*w
            p=one-l+l*fixed(110)*zz
            m=one/(p+(p.sq()-(one-l-l)*(one-fixed(110).sq())).root())
            ratio=fixed(2000)*m*(x*w.sq()+y*u.sq()+l*(z*zz+H*(one-zz.sq()).root()))/L
            minimum=min(minimum,ratio.a)
            assert ratio.a>Q
print('25 slabs, 225 exclusions, minimum ratio lower at scale',Q,minimum)
