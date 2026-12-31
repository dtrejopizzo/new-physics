from decimal import Decimal as D, getcontext
getcontext().prec=48
N=24000
pi=D('3.141592653589793238462643383279502884197169399')
def sc(x):
    s=c=D(1)
    for i in range(24,0,-1):
        s=1-x*x*s/(2*i*(2*i+1))
        c=1-x*x*c/(2*i*(2*i-1))
    return x*s,c
def ramp(t):
    return 4*(t+(-t).exp()-1) if t>0 else D(0)
pulses=range(4)
mom=[[[D(0)]*71 for _ in range(3)] for _ in pulses]
energy=[D(0)]*4
out=[[D(0)]*4 for _ in pulses]
for i in reversed(range(N)):
    t=D(2*i+1)/(2*N)
    x=t-D('.6')
    u,v=sc(3*x)
    s,c=sc(5*x)
    f=u/x/(3*pi).sqrt()
    g=(v-c)/x/(2*pi).sqrt()
    def pulse(a,b):
        y=t-D(a)/8
        z=t-D(b)/8
        return ramp(y)-ramp(y-D('.25'))-ramp(z)+ramp(z-D('.25'))
    left,right=pulse(0,3),pulse(2,6)
    bank=[left,right,pulse(0,6),pulse(4,6)]
    for j,h in enumerate(bank):
        w=h*(-energy[j]/2-h*h/(4*N)).exp()/N
        energy[j]+=h*h/N
        for k in range(71):
            mom[j][0][k]+=w
            mom[j][1][k]+=w*f
            mom[j][2][k]+=w*g
            w*=t
from math import factorial,comb
def coeff(a,b,k):
    return sum((-1)**l*comb(k,l)*a[k-l]*b[l] for l in range(k+1))/factorial(k)*(-1)**(k//2)
polys=[]
for E,(m,f,g) in zip(energy,mom):
    pol=[[D(0)]*72 for _ in range(4)]
    pol[0][0]=(1-(-E).exp())/2
    for k in range(71):
        if k%2==0:
            pol[0][k+1]=-coeff(m,m,k)/(2*pi*(k+1))
            pol[1][k]=(coeff(f,f,k)+coeff(g,g,k))/2
            pol[2][k]=coeff(f,g,k)
        else:pol[3][k]=-coeff(f,g,k)
    polys.append(pol)
def evaluate(p,x):
    v=D(0)
    for a in reversed(p):v=v*x+a
    return v
def rows(w):
    k=5-w
    return [[D(1),evaluate(a,w)+evaluate(b,k),evaluate(c,k),evaluate(d,k)] for a,b,c,d in polys]
def solve(A):
    B=[r+[D(i==j) for j in range(len(A))] for i,r in enumerate(A)]
    for i in range(len(A)):
        pivot=max(range(i,len(A)),key=lambda j:abs(B[j][i]))
        B[pivot],B[i]=B[i],B[pivot]
        if abs(B[i][i])<D('1e-30'):return None
        B[i]=[v/B[i][i] for v in B[i]]
        for j in range(len(A)):
            if j!=i:B[j]=[a-B[j][i]*b for a,b in zip(B[j],B[i])]
    return [r[len(A):] for r in B]
from functools import lru_cache
@lru_cache(None)
def tab(w):
    return rows(w)
from itertools import product
eps=D(".0000004")
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def norm(x):return dot(x,x).sqrt()

# Decimal interval operations. Absolute guard at bounded magnitude.
guard=D('1e-33')
class I:
    def __init__(self,a,b=None):
        self.a=D(a)
        self.b=self.a if b is None else D(b)
        assert D('-1e12')<self.a<=self.b<D('1e12')
    def __add__(self,v):
        v=iv(v)
        return I(self.a+v.a-guard,self.b+v.b+guard)
    __radd__=__add__
    def __neg__(self):return I(-self.b,-self.a)
    def __sub__(self,v):return self+(-iv(v))
    def __rsub__(self,v):return iv(v)+(-self)
    def __mul__(self,v):
        v=iv(v)
        a=[x*y for x in (self.a,self.b) for y in (v.a,v.b)]
        return I(min(a)-guard,max(a)+guard)
    __rmul__=__mul__
    def __truediv__(self,v):
        v=iv(v)
        assert v.a*v.b>0
        a=[x/y for x in (self.a,self.b) for y in (v.a,v.b)]
        return I(min(a)-guard,max(a)+guard)
    def root(self):return I(self.a.sqrt()-guard,self.b.sqrt()+guard)
def iv(v):return v if isinstance(v,I) else I(v)
def sq(v):return v*v
def length(x):return sum(sq(t) for t in x)
def hullmax(a):return I(max(v.a for v in a),max(v.b for v in a))
def calc(e):
    rows=[[I(t-e,t+e) for t in r[1:]] for r in tab(D('8.5'))]
    P=[I('.0005')+I('.95')*r[0] for r in rows]
    (_,a,b),(_,c,d)=rows[:2]
    det=(a*d-b*c)*I('.95')
    U=[d/det,-c/det]
    V=[-b/det,a/det]
    v=lambda x:x*(1-x)
    p,q=P[:2]
    assert p.a>D('.01') and q.a>D('.01')
    assert all(x.a>D('.002') and x.b<D('.04') for x in P)
    n=99999
    k=1035
    offset=k-n*p
    t=(1-(1-2*p)/(2*offset))/3
    assert D('.18')<t.a<t.b<D('.21')
    C=(1-3*t)/sq(v(p))
    J=(1-t)/v(p)
    threshold=-n*J-C*sq(offset)+10
    print('weight',t.a,t.b)
    print('curvature, time increment',C.a,J.a)
    print('threshold',threshold.a,threshold.b)
    assert C.a>1000 and J.a>60 and threshold.a>-10000000 and threshold.b<0
    assert length(U).a>10000 and length(V).a>10000
    assert all(max(abs(x.a),abs(x.b))<200 for x in U+V)
    K=(length(U)*v(q)/(length(V)*v(p))).root()
    assert K.a>D('.5') and K.b<2
    # normalized covariance and reduction, zero-width limit
    for i,r in enumerate(rows):
        f=I('.95')*dot(r[1:],U)
        h=I('.95')*dot(r[1:],V)
        w=[(f*x+K*h*y) for x,y in zip(U,V)]
        ratio=length(w)*v(p)/(v(P[i])*length(U))
        print('pulse',i,ratio.a,ratio.b)
        if i>=2:assert ratio.b<D('.95')
calc(D('.00000014'))
from fractions import Fraction as F
Ntr=100000
delta=F(1,10**28)
radius=F(1,10**9)
# Product relative error <= u/(1-u) by binomial domination.
def product_error(u):
    assert 0<=u<1
    return u/(1-u)
assert product_error(Ntr*radius*100)<F(11,1000)
assert 100*(delta/radius)**4/(1-(delta/radius)**2)<delta**2
assert product_error(Ntr*200*delta*500)<F(2,10**18)
assert F(2,10**8)*Ntr<F(1,100)
assert (1-F(1,10**8))*Ntr>(Ntr-1)*(1+F(1,10**8))+F(96,100)
assert F(95,100)+F(1,10**8)<F(96,100)
assert 10**16*delta**2<F(1,10**8)
print('finite width and horizon guards passed')
