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
def scores(y,r,k):
    sn,cs=trig(y)
    v,g,h,a=packet(sn,cs)
    dv=-C*sn; dg=-Z1*sn; dh=S*cs; da=(v*dv-g*dg-h*dh)/a
    b=f(540)-k*(f(8000)+y); db=-k
    j=1-b
    s=D*f(4500)+I(100000000000)-r*y*(1-y*y/f(6400))
    ds=-r*(1-3*y*y/f(6400))
    assert (s-v*f(4500)).l>=0 and (v/2-s).l>=0
    w=s/v; dw=(ds-w*dv)/v
    u=(s+w*h)/2;du=(ds+dw*h+w*dh)/2
    total=blind=full=0
    for t in (-1,1):
        P=b if t==1 else j; dP=t*db
        L=P+t*u;dL=dP+t*du
        M=s*P;dM=s*dP+ds*P
        for A,K,H in [(j*j,-j,-2*j),(b*b,b,2*b)]:
            total+=sq(A*dL+K*dM+db*(H*L+M))/(A*L+K*M)
        T=2*b*j*L+(j-b)*M
        dT=2*b*j*dL+(j-b)*dM+2*db*((j-b)*L-M)
        R=P*w;dR=dP*w+P*dw
        def info(coords):
            q=sum(sq(R*i) for i,d in coords)
            m=sum(R*i*(dR*i+R*d) for i,d in coords)
            n=sum(sq(dR*i+R*d) for i,d in coords)
            return (n+sq(T*dT-m)/(T*T-q))/T
        blind+=info([(a,da),(g,dg)])
        full+=info([(a,da),(g,dg),(h,dh)])
    return total+blind,total+full
N=400
for r,k in [(0,0),(18,7),(21,13)]:
    vals=[scores(I((2*i+1-N)*8*Q//(10*N),8*Q//(10*N)),f(r),f(k)) for i in range(N)]
    for n in (1,2,3):
        def integ(m):
            return sum((-1)**i*comb(m,i)*u**(2*i+1)/(2*i+1) for i in range(m+1))
        from math import comb
        u=box(1)
        norm=integ(2*n)
        prior=16*n*n*(integ(2*n-2)-integ(2*n-1))/(norm*f(6400))
        means=[0,0]
        prev=-norm
        for i,row in enumerate(vals):
            u=box(2*i+2-N)/N
            cur=integ(2*n)
            for l in range(2):means[l]+=row[l]*(cur-prev)/(2*norm)
            prev=cur
        print(r,k,n,*[(1/(prior+100000*m)).l//10**9 for m in means])
        if (r,k,n)==(18,7,1):
            for target in (24400,26700):
                frac=(1/I(target*10**9)-prior-100000*means[0])/(means[1]-means[0])
                print('target micro',target,'necessary shots',frac.l//Q+1)
            assert (1/(prior+100000*means[0])).l>31536*10**9
            assert (1/(prior+100000*means[1])).l>14051*10**9
            for target,limit in [(24400,23484),(26700,14544)]:
                assert (1/(prior+(100000-limit)*means[0]+limit*means[1])).l>target*10**9
