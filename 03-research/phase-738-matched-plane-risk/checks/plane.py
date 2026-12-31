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
A=[tab(D(w))[i] for w,i in [(-10,2),('3.25',2),('8.25',2),(10,0)]]
q=[1-(-e).exp() for e in energy]
print(q)
T=D(0)
for a,k in zip(A,[28578,33969,29327,7946]):
    p=D('.001')+D('.9')*(a[1]-eps)
    y=D('.9')*(norm(a[2:])+2*eps)
    h=D('.5')
    b=2*h*h*y*y
    assert b<p*p
    T+=k*y*y*(1/p*(1+h*h*y*y*D('.131')/(p*p-b))+1/(1-p-D('.000001')-2*h*y))
print(T,4/(T+80))
assert T<583 and abs(q[2]-D('.10497158'))<D('.00000002')
# Interval arithmetic, outward absolute padding at each operation.
class I:
    def __init__(self,a,b=None):
        self.l=D(a)
        self.h=self.l if b is None else D(b)
    def __add__(self,r):
        r=iv(r)
        return pad(self.l+r.l,self.h+r.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,r):return self+-iv(r)
    def __rsub__(self,r):return iv(r)+-self
    def __mul__(self,r):
        r=iv(r)
        x=[a*b for a in (self.l,self.h) for b in (r.l,r.h)]
        return pad(min(x),max(x))
    __rmul__=__mul__
    def __truediv__(self,r):
        r=iv(r)
        assert r.l>0
        return self*pad(1/r.h,1/r.l)
    def root(self):return pad(self.l.sqrt(),self.h.sqrt())
    def mag(self):return max(abs(self.l),abs(self.h))
def iv(x):return x if isinstance(x,I) else I(x)
def pad(a,b):
    assert max(abs(a),abs(b))<1000000
    return I(a-D('1e-35'),b+D('1e-35'))
def bracket(k):return I(k-1,k+2)/10000
a,b,c=map(bracket,[278837,-27350,86744])
h,j,k,o=map(bracket,[812431,22929,-106117,152678])
pii=I('3.14159265358979','3.14159265358980')
r=b/a
s=c-b*r
f=(a/(12*pii)).root()
g=b/(a*8*pii).root()
v=(s/(8*pii)).root()
aa=I('.5')-h/(2*pii*a)+ (f*f+g*g)/2
bb=I('.5')-(o-2*r*k+r*r*h)/(2*pii*s)+v*v/2
re=-(k-r*h)/(2*pii*(a*s).root())+g*v/2
im=j/(2*pii*(a*s).root())
R=[]
for x,y in [(1,0),(I('-.5'),I(3).root()/2),(I('-.5'),-I(3).root()/2)]:
    R.append([I('.10497155','.10497161')*z for z in [(aa+bb)/2+x*re+y*im,(f*g+x*f*v)/2,y*f*v/2]])
W=[[D(x) for x in t.split()] for t in ['10.59793 6.41339 6.41339','25.63968 -12.70684 -12.70684','-1.01578 21.50136 -22.73077']]
err=[sum((sum(R[i][j]*w[i] for i in range(3))-int(j==k)).mag() for j in range(3)) for k,w in enumerate(W)]
print('matrix errors',err)
n=[28578,33969,29327]
def sq(x):return x.mag()**2
V=L=D(0)
for i,j in product(range(-50,50),repeat=2):
    if min(i*i,(i+1)**2)+min(j*j,(j+1)**2)>2500:continue
    Z=[I(i,i+1)/50,I(j,j+1)/50]
    P=[D('.001')+dot(row,[1,*Z]).h for row in R]
    V=max(V,sum(p*w*w/m for p,w,m in zip(P,W[0],n)))
    coeff=[[u-z*w for u,w in zip(row,W[0])] for row,z in zip(W[1:],Z)]
    variance=sum(p*sum(sq(row[k]) for row in coeff)/n[k] for k,p in enumerate(P))
    bias=sum((D('.0005')*sum(row).mag()+e+err[0])**2 for row,e in zip(coeff,err[1:]))
    L=max(L,variance+bias)
delta=D('.9')-D('.77')-D('.0005')*sum(W[0])-err[0]
tail=(-delta**2/(2*(V+max(w/m for w,m in zip(W[0],n))*delta/3))).exp()
print('variance cap, numerator, tail, risk',V,L,tail,L/D('.77')**2+4*tail)
assert delta>D('.11') and V<D('.000326') and L<D('.00328')
assert L/D('.77')**2+4*tail<D('.00554')
assert 4/(T+80)>D('.00603')
