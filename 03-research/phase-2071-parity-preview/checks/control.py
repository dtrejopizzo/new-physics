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
    loss=f(2);W=f(9980)
    E=T+2*loss*A+sq(l)*(L-(1-loss)*(2*b*L+s*b)+(N+2*A)/4)
    J=2*l*(b-f(5000))*B
    second=E+I(max(J.h,(W*J).h))
    bias=max(sq(((w+l/2)*B+l*z*N/2)/k-y).h for w in (W,box(1)) for z in (0,loss))
    return I(bias)+second/(100000*sq(k))
best=0
for i in range(-160,161):
    for m in range(16):
        b=I(f(280).c+(2*m+1)*f(260).c//32,f(260).c//32)
        for G in (f(9000),f(10000)):
            best=max(best,bound(b,G,f(50*i)).h)
print('grid upper in 1e-9 rad^2',1+best//10**6)
assert best<24100*10**9
delta=f(400);flip=f(5);loss=f(2);dephase=f(8)
w=(1-loss)*(1-dephase)*((1-flip)*sq(1-sq(delta)/8)-flip*sq(delta)/4)
assert w.l>f(9980).c
b=f(540)
trigger=2*b*(1-b)+(1-2*b)*D/2+flip+sq(delta)
assert trigger.h<f(2010).c
assert 2*1900**2>72*100000 and 2**72>256*10**18
assert (f(241)+box(40)*sq(f(50))/8+I(1)).h<f(244).c
print('contrast lower millionths',w.l//10**9,'trigger upper millionths',trigger.h//10**9+1)
print('risk < .024226, cap 22000, overflow surcharge < 1e-20')
