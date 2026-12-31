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
    delta=I('.002')
    t=I('.03')
    k=I('.9981')
    var=t*sq(delta)
    noise=lambda p:p*(1-p)
    sigma=(var*(length(U)/length(V)*noise(P[1])/noise(P[0])).root()*k).root()
    base=length(U)*sq(var)/noise(P[0])
    print('sigma and base',sigma.a,sigma.b,base.a,base.b)
    pts=[]
    for i,j in product([-1,0,1],[-1,1]):
        z=[u*i*delta+v*j*sigma for u,v in zip(U,V)]
        assert length(z).b<D('.5')
        p=[P[0]+i*delta,P[1]+j*sigma]+[p+I('.95')*dot(r[1:],z) for p,r in zip(P[2:],rows[2:])]
        assert all(0<v.a<v.b<1 for v in p)
        pts.append(((t if i else 2-2*t)/4,z,p))
    def gain(h,j):
        v=delta if j==0 else sigma
        w=[t/2,1-t,t/2] if j==0 else [I('.5'),I(0),I('.5')]
        for a,y in h:
            if a!=j:continue
            for i in range(3):
                r=P[j]+(i-1)*v
                w[i]=w[i]*(r if y else 1-r)
        r=(w[2]-w[0])/sum(w)
        ratio=((w[0]+w[2])/sum(w)-sq(r))/(t if j==0 else 1)
        return sq(ratio)*noise(P[j])/noise(P[j]+v*r)*(1 if j==0 else sq(k))
    margins=[]
    def step(h,weights):
        w=[a/sum(weights) for a in weights]
        val=[]
        for j in range(4):
            p=[r[j] for _,_,r in pts]
            q=dot(w,p)
            if all(a<2 for a,y in h) and j<2:
                v=gain(h,j)
            else:
                cov=[sum(m*z[i]*(r-q) for m,(_,z,_),r in zip(w,pts,p)) for i in range(2)]
                v=length(cov)/noise(q)/base
            if len(h)<2:
                for y in [0,1]:
                    child=step(h+[(j,y)],[m*(r if y else 1-r) for m,r in zip(weights,p)])
                    v=v+(q if y else 1-q)*child
            val.append(v)
        if all(j==0 for j,y in h):
            best=int(len(h)==2 and sum(y for j,y in h)==1)
            margin=val[best].a-max(v.b for j,v in enumerate(val) if j!=best)
            print(h,best,margin)
            margins.append(margin)
        return hullmax(val)
    step([], [m for m,z,p in pts])
    assert min(margins)>D('.0001')
calc(D('.00000014'))
