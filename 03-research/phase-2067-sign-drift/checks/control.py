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
e=f(9997)
def rows(b,s,y,t):
    p=b*y;j=1-p;P=b if t==1 else 1-b;L=P+t*s/2
    return [(A*L+B*y*s*P,t*A,y*H*L+t*A+y*y*K*s*P+t*B*y*s,t*A/2+B*y*P)
            for A,B,H,K in [(j*j,-j,-2*j,1),(p*p,p,2*p,1),(p*j,j,j-p,-1),(p*j,-p,j-p,-1)]]
def measured(b,s,y,rs):
    out=[]
    for t,r in zip((-1,1),rs):
        v,d,a,c=rows(b,s,y,t)
        out.extend([v,d])
        k=root(r);P=b if t==1 else 1-b
        for sign in (-1,1):
            out.append(tuple((A+B+sign*r*k*(A-B))/2+(sign*k*y*P if i==1 else 0) for i,(A,B) in enumerate(zip(a,c))))
    return out
def solve(data):
    def ip(i,k):return sum(x[i]*x[k]/x[0] for x in data)
    X=ip(2,2);Y=ip(2,3);Z=ip(3,3);V=ip(2,1);W=ip(3,1);D=X*Z-sq(Y)
    l=(Y*W-Z*V)/D;r=(Y*V-X*W)/D
    return l,r
def test(b,s):
    rs=(f(-275),f(-4600))
    l,r=solve(measured(b,s,e,rs))
    def score(x):return (x[1]+l*x[2]+r*x[3])/x[0]
    pen=0;axes=[]
    for t,R in zip((-1,1),rs):
        P=b if t==1 else 1-b
        v,d,a,c=rows(b,s,box(1),t)
        sv,sd,sa,sc=map(score,(v,d,a,c))
        pen+=(1-e)*(a[0]*sq(sa-sv)+c[0]*sq(sc-sv)+d[0]*(e*(sq(sd-sa)+sq(sd-sc))+(1-e)*sq(sd-sv)))
        h=2*P/(a[0]+c[0]);g=(sa-sc)/2
        axes.append((c[0],h,g))
        _,_,a1,c1=rows(b,s,e,t)
        p=a1[0];q=c1[0];L=p+q
        pen+=4*sq(P)*(1-sq(e)) / L
        h=2*e*P/L;g=(score(a1)-score(c1))/2
        pen+=4*p*q*L*sq(g-h*R)/(sq(L)+4*p*q*sq(R))
    (u,h,g),(v,H,G)=axes
    gap=2*u*v*sq(h*G-g*H)/(u*(sq(h)+sq(g))+v*(sq(H)+sq(G)))
    return (gap-pen).l
def eff(b,s,y,rs):
    data=measured(b,s,y,rs)
    l,r=solve(data)
    return sum(sq(x[1]+l*x[2]+r*x[3])/x[0] for x in data)
def reverse(b,s):
    return (eff(b,s,box(1),(f(-300),f(-300)))-eff(b,s,e,(f(400),f(-3700)))).l
def grid(b,s,n=0):
    try:d=criterion(b,s)
    except ArithmeticError:d=-1
    if d>Q//200:return 1,d,n
    if n>=26:raise ValueError(b.c,s.c,d)
    if b.x>=s.y*2:
        m=(b.x+1)//2
        a,c=[grid(I(b.c+i*m,m),s,n+1) for i in (-1,1)]
    else:
        m=(s.y+1)//2
        a,c=[grid(b,I(s.c+i*m,0,m),n+1) for i in (-1,1)]
    return a[0]+c[0],min(a[1],c[1]),max(a[2],c[2])
for criterion in (test,reverse):
    print(criterion.__name__,grid(I(f(410).c,f(130).c),I(f(1021).c,0,f(54).c)),flush=True)

from fractions import Fraction as F
def rat(x):return F(str(x))
assert rat(.054)+rat(.1075)/2+rat(.01905)*rat(.72)/4<rat(.112)
var=rat(.112)+rat(.108)/(2*rat(.9997))+rat(.1075)*rat(.058)
risk=(var/100000*(4/(rat(.95)*rat(.019048)))**2+(rat(.72)/19)**2)/rat(.68)**2
assert risk<rat(.187)
print('uniform risk upper millionths',1+int(risk*10**6))
