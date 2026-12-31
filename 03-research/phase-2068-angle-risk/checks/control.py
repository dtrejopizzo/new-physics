from math import isqrt
Q=10**15
class I:
    __slots__=('c','x','y','r')
    def __init__(s,c,x=0,y=0,r=0):s.c=c;s.x=x;s.y=y;s.r=r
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
def eff(sign,paid):
    sn=sign*f(6000);cs=f(8000)
    v,g,h,a=packet(sn,cs)
    dv=-C*sn;dg=-Z1*sn;dh=S*cs;da=(v*dv-g*dg-h*dh)/a
    e=f(9997) if paid else box(1)
    b=f(400); G=f(9500)
    p=e*b;j=1-p
    s=G*v/2;ds=G*dv/2
    u=G*(v+h)/4;du=G*(dv+dh)/4
    rows=[]
    for t in (-1,1):
        P=b if t==1 else 1-b;L=P+t*u
        R=(f(-275) if t==-1 else f(-4600)) if paid else -sign*f(1500)
        W=f(0) if paid else sign*f(4000)
        norm=sqrt(1+sq(R)+sq(W))
        def project(h,a,g):return G*(h+R*(a*x+g*z)+W*(a*z-g*x))/(2*norm)
        O=project(h,a,g);dO=project(dh,da,dg)
        for A,B,H,K,i in [(j*j,-j,-2*j,1,0),(p*p,p,2*p,1,0),(p*j,(j-p)/2,j-p,-1,1),(p*j,(j-p)/2,j-p,-1,-1)]:
            F=B*s+i*O/2
            rows.append((A*L+e*P*F,A*t*du+e*P*(B*ds+i*dO/2),e*H*L+A*t+e*e*P*K*s+e*t*F,(A*t*u+e*P*F)/G))
    def dot(i,j):return sum(a[i]*a[j]/a[0] for a in rows)
    l,m,n,r,q=dot(2,2),dot(2,3),dot(3,3),dot(1,2),dot(1,3)
    return dot(1,1)-(n*sq(r)-2*m*r*q+l*sq(q))/(l*n-sq(m))
for sign in (-1,1):
    for paid in (True,False):
        a=eff(sign,paid)
        print(sign,paid,a.l//10**6,a.h//10**6+1)
def trig(y):
    t=box(1);sn=f(0);cs=f(0)
    for i in range(16):
        if i%2:sn+=t
        else:cs+=t
        t=t*y/(i+1)
        if i%2:t=-t
    sn.r+=100;cs.r+=100
    return sn,cs
def risk(b,G,y,paid):
    e=f(9997) if paid else box(1)
    p=e*b;j=1-p
    v,g,h,a=packet(*trig(y))
    s=G*v/2;u=G*(v+h)/4;B=G*h/2;Z=G*(a*x+g*z)/2
    l=f(6500);Y=f(1300) if paid else f(0);D2=f(-4700) if paid else f(0)
    k=f(111); center=f(4060) if paid else f(0)
    mu=(1+l/2)*B+Y*(b+s/2)+D2*b*(b+s)
    if paid:mu+=(f(-275)-f(4325)*b)*Z
    E=0
    for t in (-1,1):
        P=b if t==1 else 1-b;L=P+t*u
        r=(f(-275) if t==-1 else f(-4600)) if paid else f(0)
        V=l if t==1 else f(0)
        H=(Y-l)/(2*e)
        A=j*(j*L-e*s*P);F=p*(p*L+e*s*P)
        E+=A*sq(V)+F*sq(V+2*H+D2/sq(e))
        E+=(2*p*j*L+e*s*P*(1-2*p))*(sq(V+H)+(1+sq(r))/sq(e))+2*(V+H)*P*(B+r*Z)
    return sq(mu/k-center-y)+E/(100000*sq(k))
for paid in (True,False):
    best=0
    for i in range(-80,81):
        for m in range(16):
            b=I(f(280).c+(2*m+1)*f(260).c//32,f(260).c//32)
            for G in (f(9000),f(10000)):
                a=risk(b,G,f(100*i),paid)
                best=max(best,a.h)
    print("grid upper millionths",paid,1+best//10**9)
    assert best<f(262).l if paid else best<f(239).l
assert eff(-1,True).h<eff(-1,False).l and eff(1,True).h<eff(1,False).l
b=f(540);j=1-b;s=micro(96714,96718)
assert (s/2-f(43)*f(8000)).l>f(449).l and (s/2+f(43)*f(8000)).h<f(519).h
upper=0
for u in (f(449),f(519)):
    val=0
    for t in (-1,1):
        P=b if t==1 else j
        for A,B in ((j*j,-j),(b*b,b),(2*b*j,j-b)):
            val+=sq(A)/(A*(P+t*u)+B*s*P)
    upper=max(upper,(val*sq(f(43))).h)
floor=1/(100000*I(upper)+box(10)/sq(f(8000)))
print('total-only lower millionths',floor.l//10**9)
assert floor.l>f(268).h
coherent=0
cross=(sq(micro(17165,17165))+sq(f(92))+sq(f(8)))/16
for u in (f(449),f(519)):
    val=0
    for t in (-1,1):
        P=b if t==1 else j;L=P+t*u
        for A,B in ((j*j,-j),(b*b,b),(b*j,j),(b*j,-b)):
            val+=sq(f(43))*sq(A)/(A*L+B*s*P)
        val+=4*sq(P)*cross/(2*b*j*L+(j-b)*s*P)
    coherent=max(coherent,val.h)
allfloor=1/(100000*I(coherent)+box(10)/sq(f(8000)))
print('full lower millionths',allfloor.l//10**9)
