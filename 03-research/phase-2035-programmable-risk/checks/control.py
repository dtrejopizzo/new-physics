from math import isqrt
Q=10**12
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
def f(a,b=None):return I(a*10**6,(a if b is None else b)*10**6)
one=I(Q)
b=f(54000)
c=f(892000)
base=f(102168)
V=f(900000)*f(214922,214927)
k=f(69649,69652)/f(214922,214927)
S=f(900000)*f(19048,19050)
Z0=f(19100,19101)
Z1=f(25842,25846)
def data(t):
    u=t.sq()
    sin=t*(one-u/I(6*Q)*(one-u/I(20*Q)*(one-u/I(42*Q)*(one-u/I(72*Q)*I(Q-Q//100,Q)))))
    a=u/I(2*Q)*(one-u/I(12*Q)*(one-u/I(30*Q)*(one-u/I(56*Q)*I(Q-Q//100,Q))))
    l=one-k*a
    B=S*sin/l
    E=S*(one-(one-k)*a)/l.sq()
    Z=f(900000)*(Z0+Z1*(one-a))/l
    H=f(900000)*(k*(Z0+Z1)-Z1)*sin/l.sq()
    C=(V.sq()-B.sq()-Z.sq()).root()
    G=-(B*E+Z*H)/C
    return B,E,Z,H,C,G
def check(params,x,n):
    B,E,Z,H,C,G=params
    h=(one-x.sq()).root()
    m=one-n.sq()
    t=V+x*Z+n*h*B
    d=x*H+n*h*E
    L=base+c*t
    F=(one-b)/(one-b-t)+b/(b+t)+c.sq()/L
    y=x*V+Z
    den=L.sq()-m*((h*C).sq()+y.sq())
    if den.a<=0:return Q
    j=c*d/L
    r=h*(G-j*C)
    s=H-j*y
    return (F*d.sq()+m/L*(r.sq()+s.sq()+m*(h*C*r+y*s).sq()/den)).b
def prove(t):
    P=data(t)
    target=(f(1293)+f(35)*t+f(500)*t.sq()).a
    stack=[(I(-Q,Q),I(-Q,Q))]
    count=0
    while stack:
        x,n=stack.pop()
        if check(P,x,n)<=target:
            count+=1
            continue
        if (x.b-x.a)**2>(n.b-n.a)*Q:
            z=(x.a+x.b)//2
            stack.extend([(I(x.a,z),n),(I(z,x.b),n)])
        else:
            z=(n.a+n.b)//2
            if n.b-n.a<10**6:raise ValueError(t.a,x.a,n.a)
            stack.extend([(x,I(n.a,z)),(x,I(z,n.b))])
    return count
print('cells',sum(prove(I(i*Q//100,(i+1)*Q//100)) for i in range(80)))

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
assert F(145,1000)+pad<A<F(146,1000)-pad
assert F(69,1000)+pad<2*extra*l/h<2*extra<F(70,1000)-pad
assert F(19,1000)+pad<pref*det*l/2<pref*det*h/2<F(193,10000)-pad
print([int(z*10**7) for z in (A,2*extra*l/h,2*extra,pref*det*l/2,pref*det*h/2)])
assert F(19100,10**6)+pad<pref*(a*a-c*c+F(3,4)*(B*B-D*D))/2<F(19101,10**6)-pad
assert F(25842,10**6)+pad<pref*l*(a*B-c*D)/2<pref*h*(a*B-c*D)/2<F(25846,10**6)-pad
def q(x):return F(x,10**6)
assert q(145273)<A-pad<A+pad<q(145275)
assert q(69649)<2*extra*l/h-pad<2*extra+pad<q(69652)
assert q(19048)<pref*det*l/2-pad<pref*det*h/2+pad<q(19050)
D=q(214927)
R=D/q(19048)
b=F(54,1000)
N=100000
w=F(4,5)
def I(p):return (1-b)/(1-p)+b/p+(1-2*b)**2/(p+b-2*p*b)
p=b+F(9,10)*q(214922)
s=F(9,10)*q(19050)
lower=1/(N*s*s*(7*I(p)+3*I(p-w*s))/10+F(987,100)/w**2)
print('lower millionths',lower*10**6//1)
def W(x):return x*(1-x)
def var(v):
    return ((R**2+w*w)*W(b+v)+w*w*W(b))/(N*v*v)
v0=F(174,1000)
assert var(v0)<F(75,10000)
assert (W(b+v0)+W(b))/(N*v0*v0)<F(8,100000)
assert (R+w)/(N*v0)<F(7,10000)
assert 1/(N*v0)<F(6,100000)
def moments(v,m):
    z=[1,0]
    for n in range(2,7):
        z.append(sum(comb(n-1,k-1)*v*m**(k-2)*z[n-k] for k in range(2,n+1)))
    return z
L=moments(F(75,10000),F(7,10000))
B=moments(F(8,100000),F(6,100000))
print('moments',[(x*10**9//1)+1 for x in L],B[4]*10**12//1)
for t,v,m in [(F(7,100),F(8,100000),F(6,100000)),(F(65,100),F(75,10000),F(7,10000))]:
    assert t*t/(2*(v+m*t/3))>27
assert sum(F(27**i,fac(i)) for i in range(65))>5*10**11
def coslo(t):return 1-t*t/2+t**4/24-t**6/720
def sinlo(t):return t-t**3/6+t**5/120-t**7/5040
k=q(69649)/D
assert k>F(324,1000) and q(69652)/q(214922)<F(325,1000)
assert (1-coslo(w))*F(325,1000)<F(1,10)
assert F(9,10)*(q(145273)+q(69649)*coslo(w))>v0
def bound(i):
    t=F(i,1000)
    x=t+F(1,1000)
    y=sinlo(t)/(1-k*(1-coslo(t)-t**8/40320))
    v=F(9,10)*(q(145273)+q(69649)*coslo(x))
    bias=x-y+y**5/20
    return bias*bias+(1-y**4/4)**2*var(v)+bias*x**3*var(v)
print('leading millionths',max(map(bound,range(800)))*10**6//1+1)
assert (pi+F(1,10**15))**2<F(987,100)
assert lower>q(6894)
assert max(map(bound,range(800)))<q(6577)
assert L[4]<q(169) and L[6]<q(7) and B[4]<F(2,10**8)
assert F(7,10000)*F(75,10000)<q(6)
assert w-sinlo(w)/(1-k*(1-coslo(w)-w**8/40320))+w**5/20<F(22,1000)
assert sum(F(comb(10,j),400)*w**(10-j) for j in range(5,11))+F(6,10)<F(3,2)
tail=F(1,10**11)
d=F(93,100)
def root(x):
    from math import isqrt
    return F(isqrt((x*10**24)//1)+1,10**12)
a1=root(L[2]*tail)+root(L[2]*B[2])/d
a2=2*(F(6,100000)*L[2]+7*root(L[4]*tail))+4*root(L[4]*B[4])
a3=q(6)+root(L[6]*tail)+3*root(L[6]*B[2])/d**4
cov=F(14,100000)
assert (R*q(19050)+w*F(25,100))/(N*v0**2)<cov
a1=8*root(L[2]*tail)+cov+root(L[2]*B[4])/d
a3=q(6)+22*root(L[6]*tail)+3*(3*L[2]*cov+4*F(7,10000)*F(6,100000)*L[2])+9*root(L[6]*B[4])
def quartic(i):
    y=F(i,1000)
    x=y+F(1,1000)
    m=F(7,10)
    return -y*y+F(11,1000)*x+F(525,1000)*x**6+(x/2-F(63,100)*y**5)*m+max(abs(F(525,1000)*z**4-F(1,10)) for z in (x,y))*m**2+sum(F(comb(10,j),400)*x**(10-j)*m**(j-4) for j in range(7,11))
assert max(map(quartic,range(800)))<F(9,100)
risk=q(6577)+F(44,1000)*a1+F(102,100)*a2+a3+F(9,100)*L[4]/d**4+3*tail
assert w**2*(F(1,3)-2/F(987,100))<F(84,1000)
direct=1/(N*(q(1293)+q(35)*F(24,100)+q(500)*F(84,1000))+F(987,100)/w**2)
print('stored upper millionths',risk*10**6//1+1,'direct lower millionths',direct*10**6//1)
assert risk<direct
assert risk<q(6632)<q(6677)<direct
assert 6/d**5<9
