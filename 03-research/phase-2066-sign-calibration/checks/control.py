from fractions import Fraction as Q
def f(x):return Q(str(x))
class I:
    def __init__(self,l,h=None):
        self.l=l
        self.h=l if h is None else h
    def __add__(x,y):
        y=box(y)
        return I(x.l+y.l,x.h+y.h)
    __radd__=__add__
    def __neg__(x):return I(-x.h,-x.l)
    def __sub__(x,y):return x+(-box(y))
    def __rsub__(x,y):return box(y)+(-x)
    def __mul__(x,y):
        y=box(y)
        v=[a*b for a in (x.l,x.h) for b in (y.l,y.h)]
        return I(min(v),max(v))
    __rmul__=__mul__
    def __rtruediv__(x,y):return box(y)/x
    def __truediv__(x,y):
        y=box(y)
        assert y.l>0
        return x*I(1/y.h,1/y.l)
def box(x):return x if isinstance(x,I) else I(Q(x))
def sq(x):
    y=x*x
    return I(max(0,y.l),y.h)
N=100000
eta=f(.9997)
B=I(f(.028),f(.054)); S=I(f(.0967),f(.1075))
def invroot(r):
    from math import isqrt
    n=10**10
    a=isqrt(int(n*n/(1+r*r)))
    return I(Q(a,n),Q(a+1,n))
def cells(b,s):
    e=eta;p=e*b;j=1-p
    for t,r in [(-1,f(.04)),(1,f(-.37))]:
        P=b if t==1 else 1-b
        L=P+t*s/2
        yield j*(j*L-e*s*P),t*sq(j),-2*t*e*j
        yield p*(p*L+e*s*P),t*sq(p),2*t*e*p
        k=invroot(r)
        for i in (-1,1):
            yield p*j*L+e*s*P*(1-2*p+i*r*k)/2,t*p*j+i*e*P*k,t*e*(1-2*p+i*k)
floors=[p.l for p,v,d in cells(B,S)]
lips=[max(abs(d.l),abs(d.h)) for p,v,d in cells(B,S)]
assert min(floors)>0
# Q from register count and D from double
assert (B+S/2).h<f(.108)
assert (B*(B+S)).h<f(.00873)
assert 2*f(.108)/f(.0967)-1<f(1.24)
cost=(f(1.24)*f(.233)+f(.094)/(eta*f(.0967)))**2/N
plug=sum(l*l/p for p,l in zip(floors,lips))*cost
def compare(b,s):
    X=Y=Z=loss=price=0; rows=[]
    for t,r in [(-1,f(.04)),(1,f(-.37))]:
        P=b if t==1 else 1-b
        z=t/P; L=1+s*z/2
        def axis(e):
            p=e*b;j=1-p;C=p*j
            x=s/(2*b*j)
            A=L+(1-2*p)*x
            D=(L-e*s/j)*(L+s/b)
            return C,x,A,D,e/(C*A),-x*z/D
        C,x,A,D,h,g=axis(1)
        R=P*(L-s/(1-b)); rows.append((R,g,h))
        X+=R*sq(g); Y+=R*g*h; Z+=R*sq(h)
        C,x,A,D,h,g=axis(eta)
        loss+=P*2*C*A*D*sq(h*r-g)/(sq(A)+D*r*r)
        e=I(eta,1); j=1-e*b
        price+=P*(sq(z)*(s/(j*sq(L-e*s/j))+b/(L+s/b))+2*(L+s/(2*b))/(b*sq(j*L+s/(2*b)-e*s)))
    R0,g0,h0=rows[0];R1,g1,h1=rows[1]
    gap=2*b*(1-b)*R0*R1*sq(g0*h1-g1*h0)/(X+Z)
    inv=sum(sq(v).h/(p.l**2*N) for p,v,_ in cells(b,s))
    from math import isqrt
    lim=Q(isqrt(int(b.h*(b.h+s.h)*10**12))+1,10**6)
    pe=sum(l*l/p for p,l in zip(floors,lips))*(f(1.24)*f(.233)+lim/(eta*f(.0967)))**2/N
    err=2*inv+2*pe
    return (gap.l,loss.h,(1-eta)*price.h,err)
def test(n,m):
    worst=None
    for i in range(n):
        for j in range(m):
            def cut(x,i,n):
                h=(x.h-x.l)/n
                return I(x.l+i*h,x.l+(i+1)*h)
            a,c,d,e=compare(cut(B,i,n),cut(S,j,m))
            row=(a-c-d-e,a,c,d,e,i,j)
            if worst is None or row<worst:worst=row
    print('grid',n,m,'floored diagnostics: margin gap mismatch wait calibration (millionths), indices',*[int(v*10**6) for v in worst[:5]],*worst[5:])
    return worst[0]
print('plugin upper millionths',1+int(plug*10**6))
assert test(160,16)>f(.005)
assert f(.108)/(2*eta)<f(.233)**2
assert 1-f(.85)/2834>=eta
assert f(.9)*f(.214922)/2>f(.0967) and f(.214927)/2<f(.1075)
assert (f(.9)*f(.019048)/4)**2*f(.005)>f(.000000091)
