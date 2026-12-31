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
def prod(x,y):
    z=[0]*33
    for i,a in enumerate(x):
        for j,b in enumerate(y):z[i+j]+=a*b
    return z
def bern(z):
    # h in [0,1/2], extrapolated secant at h
    w=[z[0]+z[1]/2]+[x/2 for x in z[2:]]
    return [sum(w[j]*F(comb(i,j),comb(31,j)*2**j) for j in range(i+1)) for i in range(32)]
def split(z,n):
    if not n:return [(min(z),max(z))]
    a=[];b=[]
    while z:
        a.append(z[0]);b.append(z[-1])
        z=[(x+y)/2 for x,y in zip(z,z[1:])]
    return split(a,n-1)+split(b[::-1],n-1)
def columns():
    k=F(324070,1000000)
    for (i,j),(m,n) in [((u,v),(u,v)),((flip(u),flip(v)),(flip(u),flip(v))),((u,v),(flip(u),flip(v)))]:
        X=prod([a+b for a,b in zip(i,j)],[a+b for a,b in zip(m,n)])
        Y=[k*a-b-c for a,b,c in zip(X,prod(i,n),prod(j,m))]
        for z in [X,Y]:
            yield [F(9,10)*pref*y for y in z]
    yield [F(9,10)*pref*(a-b) for a,b in zip(prod(v,flip(u)),prod(u,flip(v)))]
polys=list(columns())
assert F(324068,10**6)<(2*extra*l/h-pad)/(A+pad+2*extra*l/h-pad)
assert (2*extra+pad)/(A-pad+2*extra+pad)<F(324072,10**6)
for z in (u,v):
    assert sum(map(abs,z))<5 and sum(i*abs(x) for i,x in enumerate(z))<5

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
assert all(max(map(abs,bern(z)))<1 for z in polys)
ep=[[box((z[0],z[0])) for z in polys]]
mid=list(zip(*[[box(pair) for pair in split(bern(z),4)] for z in polys]))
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
    z=((e*s+f*t).sq()+(g*s+h*t).sq()).root().b
    if z<=max(x,y):return max(0,x,y)
    return max(0,-((x*y-z*z)//(2*z-x-y)))
def polygon(data,end):
    l=0 if end else -max(cap(row,-one,I(0)) for row in data)
    r=max(cap(row,one,I(0)) for row in data)
    slopes=[-500,-300,-200,-150,-120,-100,-85,-75,-65,-55,-50,-45,-40,-35,-30,-25,-20,-15,-10,-5,0,5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,90,100,120,150,200,300,500]
    hull=[]
    for i in slopes:
        s=I(i*Q//1000)
        y=1000*max(cap(row,s,t) for row in data for t in (one,-one))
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
def check(i):
    t=I(i*Q//100,(i+1)*Q//100)
    ph=phase(t)
    m=polygon(rows(mid,ph),False)
    e=polygon(rows(ep,ph),True)
    v=max((score(a,d,b,s*f),a,d,b,s*f) for a,d in m for b,f in e+m for s in (-1,1))
    goal=129300000000000000+35*i*10**12+500*i*i*10**10
    assert v[0]<=goal,(i,v)
    # Synchronous upper bound before recombination
    a,b,c,d=ph
    # replace by midpoint moment difference for Z, H
    xx=rows(ep,ph)[0]
    z=(xx[0]-xx[2])/I(2*Q)
    H=(xx[1]-xx[3])/I(2*Q)
    gS=I(171432000,171450000)*(one+k*a)
    high=0
    for j in range(-20,20):
        x=I(j*Q//20,(j+1)*Q//20)
        lam=I(540000000)+I(1934298000,1934343000)+x*z
        val=(x*H).sq()/(lam*(one-lam))+(one-x.sq())*gS.sq()/(I(540000000)+I(8920000000)*lam)
        high=max(high,val.b)
    assert high*Q<=goal,(i,high)
    return (goal-v[0])//10**14,(goal-high*Q)//10**14
margins=list(map(check,range(80)))
print('minimum envelope slack in millionths, residual and synchronous',min(a for a,b in margins),min(b for a,b in margins))
