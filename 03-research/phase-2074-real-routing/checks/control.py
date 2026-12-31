from math import isqrt
Q=10**15
class I:
    __slots__=('c','x','y','r')
    def __init__(s,c,x=0,y=0,r=0):s.c=c;s.x=x;s.y=y;s.r=r
    def __pow__(s,n):return s*(s**(n-1)) if n else box(1)
    def rad(s):return abs(s.x)+abs(s.y)+s.r
    @property
    def l(s):return s.c-s.rad()
    @property
    def h(s):return s.c+s.rad()
    def __add__(a,b):
        b=box(b);return I(a.c+b.c,a.x+b.x,a.y+b.y,a.r+b.r)
    __radd__=__add__
    def __neg__(a):return I(-a.c,-a.x,-a.y,a.r)
    def __sub__(a,b):return a+(-box(b))
    def __rsub__(a,b):return box(b)+(-a)
    def __mul__(a,b):
        b=box(b)
        return I(a.c*b.c//Q,(a.x*b.c+b.x*a.c)//Q,(a.y*b.c+b.y*a.c)//Q,
                 (abs(a.c)*b.r+abs(b.c)*a.r+a.rad()*b.rad())//Q+4)
    __rmul__=__mul__
    def __truediv__(a,b):
        b=box(b)
        if b.l<=0:raise ArithmeticError
        c=b.c
        return a*I(Q*Q//c,-b.x*Q*Q//(c*c),-b.y*Q*Q//(c*c),
                   (b.r*b.l+b.rad()**2)*Q*Q//(c*c*b.l)+4)
    def __rtruediv__(a,b):return box(b)/a
def box(x):return x if isinstance(x,I) else I(x*Q)
def f(n):return I(n*(Q//10000))
def sq(x):return x*x
def root(r):
    z=isqrt(Q**4//(Q*Q+r.c*r.c))
    return I(z,r=1)
def span(l,h):return I((l+h)//2,r=(h-l+1)//2)
def sqrt(x):
    assert x.l>0
    return span(isqrt(x.l*Q),isqrt(x.h*Q)+1)
def micro(l,h):return span(l*10**9,h*10**9)
D=micro(214922,214927);C=micro(69649,69652);S=micro(19048,19050)
Z0=micro(19100,19101);Z1=micro(25842,25846)
z=(Z0+Z1)/D;x=sqrt(1-z*z)
def packet(sn,cs):
    v=D-C*(1-cs); g=Z0+Z1*cs; h=S*sn
    a=sqrt(v*v-g*g-h*h)
    return v,g,h,a
def trig(y):
    t=box(1);sn=f(0);cs=f(0)
    for i in range(16):
        if i%2:sn+=t
        else:cs+=t
        t=t*y/(i+1)
        if i%2:t=-t
    sn.r+=100;cs.r+=100
    return sn,cs
def bound(b,G,y):
    v,g,h,a=packet(*trig(y))
    s=G*v/2;B=G*h/2;u=(s+B)/2
    L=b+u;N=2*b+s;A=b*(b+s);T=N-2*A
    l=f(6500);k=f(111)
    loss=f(6);W=f(9980);q=f(1)
    E=T+4*loss*A+2*q+sq(l)*(L-(1-loss)*(2*b*L+s*b)+(N+2*q+2*(A+q*N+q*q))/4)
    J=2*l*(b-f(5000))*B
    second=E+I(2000000000)+I(max(J.h,(W*J).h))
    bias=max(sq(((w+l/2)*B+l*z*(N-f(1800))/2+eps)/k-y).h for w in (W,box(1)) for z in (0,loss) for eps in (I(2000000000),I(-2000000000)))
    bias=max(bias,*(sq(((w+l/2)*B+l*loss*(b-f(900)+j*s)/2+eps)/k-y).h for w in (W,box(1)) for j in (0,1) for eps in (I(2000000000),I(-2000000000))))
    return I(bias)+second/(100000*sq(k))
best=0
for i in range(-160,161):
    for m in range(16):
        b=I(f(280).c+(2*m+1)*f(260).c//32,f(260).c//32)
        for G in (f(9000),f(10000)):
            best=max(best,bound(b,G,f(50*i)).h)
print('grid upper in 1e-9 rad^2',1+best//10**6)
assert best<24110*10**9
delta=f(400);flip=f(5);loss=f(5);infill=f(1);dephase=f(4)
r=loss+infill
odd=(1-r)*sq(1-sq(delta)/8)-sq(r*delta/4)
w=(1-dephase)*((1-flip)*odd-flip*(sq(delta)/4+sq(r/4)))
assert ((1-f(1))*w).l>f(9980).c
b=f(540)
trigger=2*b*(1-b)+(1-2*b)*D/2+flip+sq(delta+loss)+2*loss+2*f(1)*b*(b+D/2)
assert trigger.h<f(2020).c
assert 2*1800**2>64*100000 and 2**64>256*10**16
assert (I(24110*10**9)+box(40)*sq(f(50))/8+I(1)).h<I(24236*10**9).c
print('contrast lower millionths',((1-f(1))*w).l//10**9,'trigger upper millionths',trigger.h//10**9+1)
print('risk < .024236, cap 22000, overflow surcharge < 1e-18')
# Illustrative time unit. Peak 4, slew 16, area pi, delay .25.
from fractions import Fraction as F
def atan(z,n):
    return sum((-1)**i*z**(2*i+1)/(2*i+1) for i in range(n))
lo=16*atan(F(1,5),10)-4*atan(F(1,239),3)
hi=16*atan(F(1,5),11)-4*atan(F(1,239),2)
assert F(314159,100000)<lo<hi<F(314160,100000)
assert 1<lo and F(10353,10000)<hi/4+F(1,4)<F(10354,10000)
assert lo/4+F(1,4)>F(10353,10000)
# Energies in hbar per unit time, kT = 1, bare gap 4.
# Both shifted gaps >=2 so fermi factor <1/5 by exp(2)>4.
assert 1+2+2**2//2>4
t=F(26,25)+F(1,4)
for rate in [F(38,100000),F(11,100000)]:
    assert rate*t<F(5,10000) and rate*t/5<F(1,10000)
assert F(3,10000)*t<F(4,10000)
assert (r*delta/4*f(2160)).h<I(2000000000).c
# A real rotation of arbitrary reduced angle <= pi/2, peak 4 and slew 16.
assert hi/2/4+F(1,4)<F(65,100)
assert F(65,100)*F(15,100000)<F(1,10000)
print('routing duration .65, loss rate .00015, leakage < .000002')
