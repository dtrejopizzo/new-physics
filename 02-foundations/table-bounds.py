"""Solver-free fixed-menu verification. Python standard library only."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path
from math import isqrt
import json


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def reviewed(name, digest):
    path = Path(__file__).with_name(name)
    check(sha256(path.read_bytes()).hexdigest() == digest, name)
    return path


source = reviewed("probe-cost.py", "a7f1db12fd5b264f4c25ace0a31a232830a2587a733edd6ff0c8146f38841608")
with redirect_stdout(StringIO()):
    base = run_path(str(source))
data = json.loads(reviewed("table-witness.json",
    "29bff0fcadd6f9b32fb337acde17fe8d1e4ed2674dcebdd8f9e94757480f5a07").read_text())

U = 10**105
class I:
    __slots__ = ("l","h")
    def __init__(self, l, h):
        self.l,self.h = l,h
    def __add__(self,b):
        b=iv(b)
        return I(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self):
        return I(-self.h,-self.l)
    def __sub__(self,b):
        return self+(-iv(b))
    def __rsub__(self,b):
        return iv(b)+(-self)
    def __mul__(self,b):
        b=iv(b)
        a=(self.l*b.l,self.l*b.h,self.h*b.l,self.h*b.h)
        return I(min(a)//U,-(-max(a)//U))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=iv(b)
        check(b.l*b.h>0,"division")
        return self*I(U**2//b.h,-((-U**2)//b.l))
    def __rtruediv__(self,b):
        return iv(b)/self
    def root(self):
        check(self.l>=0,"square root")
        return I(isqrt(U*self.l),isqrt(U*self.h)+1)


def iv(a):
    if isinstance(a,I):return a
    if isinstance(a,int):return I(a*U,a*U)
    x=F(a)*U
    return I(x.numerator//x.denominator,-((-x.numerator)//x.denominator))


def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mv(m,x):return [dot(r,x) for r in m]
def mm(m,n):return [[dot(r,c) for c in zip(*n)] for r in m]
def diag(n):return [[iv(int(i==j)) for j in range(n)] for i in range(n)]
def plus(m,n,k=1):return [[x+k*y for x,y in zip(a,b)] for a,b in zip(m,n)]
def scaled(m,k):return [[x*k for x in row] for row in m]
def rows(m):return [list(map(iv,r)) for r in m]
def unit(x):
    norm=dot(x,x).root()
    return [a/norm for a in x]


def solve(m,b):
    mat=[row+[y] for row,y in zip(m,b)]
    for i in range(len(b)):
        q=mat[i][i]
        mat[i]=[a/q for a in mat[i]]
        for j in range(len(b)):
            if j!=i:
                mat[j]=[x-mat[j][i]*y for x,y in zip(mat[j],mat[i])]
    return [row[-1] for row in mat]


four=range(4)
five=range(5)
ix=range(25)
ar=base["A"]
A=rows(ar)
E=diag(4)
B=rows(base["B"])
det=base["d"]["lib"]["base"]["det"]


def projector(a,b,brackets):
    raw=[[ar[i][j]*(a if i<2 else -b)/ar[i][i] for j in four] for i in four]
    def poly(x):
        return det([[raw[i][j]-x*int(i==j) for j in four] for i in four])
    roots=[]
    for lo,hi in brackets:
        lo,hi=F(lo),F(hi)
        s=poly(lo)
        check(s*poly(hi)<0,"bracket")
        for _ in range(215):
            z=(lo+hi)/2
            t=poly(z)
            check(t!=0,"exact root")
            if s*t>0:lo=z
            else:hi=z
        roots.append(I(iv(lo).l,iv(hi).h))
    m=rows(raw)
    total=scaled(E,0)
    for i in (2,3):
        r=E
        for j in four:
            if j!=i:
                r=mm(r,scaled(plus(m,E,-roots[j]),1/(roots[i]-roots[j])))
        total=plus(total,r)
    return total


P=projector(10,1,[(-1,"-.1"),("-.1",0),(0,1),(1,20)])
Q=projector(1,10,[(-20,-1),(-1,0),(0,".1"),(".1",1)])
V=scaled(E,0)
for i in four:
    for j in range(i,4):
        val=A[i][j]-sum(V[k][i]*V[k][j] for k in range(i))
        V[i][j]=val.root() if i==j else val/V[i][i]
ports=[unit(list(map(iv,r))) for r in [[1,-1,1,-1,0],[1,-1,-1,1,0],[3,3,-2,-2,-2],[0,0,1,1,-2]]]
frames=[]
for t in (0,1):
    cols=[]
    for k in (0,2):
        pair=[P,Q] if k==0 else [plus(E,P,-1),plus(E,Q,-1)]
        vecs=[]
        for i in (k,k+1):
            y=solve(plus(*pair),[r[i] for r in B])
            vecs.append([a*A[i][i].root() for a in mv(V,mv(pair[t],y))])
        u=unit([x-y for x,y in zip(*vecs)])
        w=unit([x-y*dot(u,vecs[0]) for x,y in zip(vecs[0],u)])
        cols.extend([u,w])
    frames.append(cols)

# Complex intervals are pairs. The Choi convention is input first.
zero=iv(0)
def cm(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def cj(x):return (x[0],-x[1])
def ca(x,y):return (x[0]+y[0],x[1]+y[1])
def cs(x,r):return (x[0]*r,x[1]*r)
def csum(v):
    s=(zero,zero)
    for x in v:s=ca(s,x)
    return s


def pd(m,label):
    # Round realification to nearest grid and subtract a row-sum error guard.
    # Strict positive leading minors by integer Bareiss elimination.
    n=len(m)
    grid=10**34
    a=[[0]*(2*n) for _ in range(2*n)]
    for i in range(n):
        for j in range(i,n):
            z=m[i][j]
            for x in z:check((x.h-x.l)*grid<U,label+" enclosure")
            r,b=[(x.l+x.h)*grid//(2*U) for x in z]
            if i==j:b=0
            a[i][j]=a[j][i]=a[i+n][j+n]=a[j+n][i+n]=r
            a[i+n][j]=a[j][i+n]=b
            a[j+n][i]=a[i][j+n]=-b
    for i in range(2*n):a[i][i]-=4*n
    prev=1
    for k in range(2*n):
        piv=a[k][k]
        check(piv>0,label+" pivot "+str(k))
        for i in range(k+1,2*n):
            for j in range(i,2*n):
                t=a[i][j]*piv-a[i][k]*a[k][j]
                val,rem=divmod(t,prev)
                check(rem==0,"Bareiss")
                a[i][j]=a[j][i]=val
        prev=piv


def val(x):return iv(F(x,data["scale"]))
def matrix(key):
    m=data[key]
    for i,row in enumerate(m):
        for j,(a,b) in enumerate(row):
            check(m[j][i]==[a,-b],key+" Hermitian")
    return [[(val(x),val(y)) for x,y in row] for row in m]


J,Y,R,X=map(matrix,("j","Y","R","X"))
lam=val(data["lam"])
Y[4][4]=(iv("23.75")-sum(Y[i][i][0] for i in four),zero)
for i in five:
    for j in five:
        J[5*i+4][5*j+4]=ca((iv(int(i==j)),zero),cs(csum(J[5*i+k][5*j+k] for k in four),-1))
        R[20+i][20+j]=ca((lam*int(i==j),zero),cs(csum(R[5*k+i][5*k+j] for k in four),-1))
check(lam.l>0,"lambda")
pd(J,"J")
pd([[ca(cs(Y[i%5][j%5],int(i//5==j//5)),cs(J[i][j],-1)) for j in ix] for i in ix],"recovery cap")
pd(R,"R")
print("primal channel, recovery cap and dual recovery matrix positive")

f,nu,tv=[list(map(val,data[k])) for k in ("f","nu","tv")]
nu[-1]=1-sum(nu[:-1])
check(min(x.l for x in nu)>0,"design")
for i in range(0,160,5):
    tv[i+4]=-sum(tv[i:i+4])
    check(sum(max(abs(v.l),abs(v.h)) for v in tv[i:i+5])*5000<=2*U,"TV")
# tv is twice the shift under either model, TV = sum(abs(tv))/4.
G,D,v,times,gram,p,pl,sc=[base[k] for k in ("G","D","v","times","gram","p","plus","sc")]
S=[[ca(cs(X[i//5][j//5],int(i%5==j%5)),R[i][j]) for j in ix] for i in ix]
d0=-sum(X[i][i][0] for i in five)-lam*iv("23.75")
d1=zero
a0=1/iv(5).root()
worst=0
center=1-iv("0.0000003176474")
second=zero
k=0
for i in four:
    b=pl(v[i+1],sc(-G[i+1][0]/G[0][0],v[0]))
    mean=iv((1/p+gram(times(D,b),times(D,b))/ar[i][i]/G[0][0])/2)
    cross=iv(gram(times(D,b),times(D,v[0]))/G[0][0])/A[i][i].root() if i<2 else zero
    for sign in (1,-1):
        z=[(iv(1),zero)]
        for j in four:
            u=sign*V[j][i]/A[i][i].root()
            z.append((u,zero) if i<2 else (zero,u))
        z=[cs(y,1/iv(2).root()) for y in z]
        pole=1/(mean+sign*cross)
        check(0<pole.l<pole.h<U,"transmission")
        for frame in frames:
            gap=zero
            for bit in (1,-1):
                arow,brow=[],[]
                for l in five:
                    out=[(a0,zero)]
                    for j in four:
                        c=[ports[h][l]*frame[h][j]*bit for h in four]
                        out.append((c[0]+c[1],c[2]+c[3]))
                    amp=csum(cm(cj(x),y) for x,y in zip(out,z))
                    q=pole*iv(".998")*cm(amp,cj(amp))[0]+(1-pole*iv(".998"))/5
                    vec=[cm(cj(x),y) for x in z for y in out]
                    w=nu[k//10]
                    check((w-f[k]).l>0,"positive factor")
                    g=-f[k]*w/(w-f[k])
                    arow.append(f[k]);brow.append(g)
                    y=(1-f[k]/w)/center-1
                    check(max(abs(y.l),abs(y.h))*1000000<1110*U,"score bound")
                    second+=w*q*y*y/2
                    value=zero
                    for m in ix:
                        for n in range(m,25):
                            effect=cm(vec[m],cj(vec[n]))
                            value+=cm(cj(effect),J[m][n])[0]*(1 if m==n else 2)
                            S[m][n]=ca(S[m][n],cs(effect,f[k]*pole))
                    p0=pole*value+(1-pole)/5+tv[k]/2
                    p1=q-tv[k]/2
                    check(p0.l>0 and p1.l>0,"probabilities")
                    delta=p0.root()-p1.root()
                    gap+=delta*delta/4
                    check((p0/p1).h*10000<=10023*U and (p1/p0).h*10000<=10023*U,"tilted step")
                    d0+=f[k]*(1-pole)/5
                    d1+=g*q
                    k+=1
                for h,row in enumerate((arow,brow)):
                    guard=I(0,max(t.h for t in row)-min(t.l for t in row))*iv(".0001")
                    if h==0:d0-=guard
                    else:d1-=guard
            worst=max(worst,gap.h)
check(k==160,"complete table")
pd(S,"separating price")
check(worst*10**12<76050*U,"primal deficit")
check((d0.l+d1.l)*10**12>4*76000*U,"dual deficit")
print("all 160 conditional probabilities priced, 7.600e-8 < 1-affinity < 7.605e-8")
print("lower prices in units 1e-15",d0.l*10**15//U,d1.l*10**15//U)
check((1-d0/2-(1-iv(".000000076"))*center).h<0,"center P")
check(((1-d1/2)*center-(1-iv(".000000076"))).h<0,"center Q")
print("reference second moment units 1e-15",second.l*10**15//U)
check((second-iv(".0001")*iv(".00111")*iv(".00111")-iv(".000000151")).l>0,"second moment")
print("PASS")

# Rational margins for the adaptive converse and the stationary test.
def exp_bound(t,upper):
    check(0 <= t <= 50,"exponential domain")
    term=total=F(1)
    for j in range(1,141):
        term*=t/j
        total+=term
    return total+term if upper else total


b=F("7.605e-8")
n=52500000
u=2*b/(1-b)
h=F(".0016")
v0=F(".01")
v=v0+n*u
check(1+F(".0004")**2/2>1/(1-b),"cosh padding")
check(F("1.6")**2*u<F(".0008")**2,"normal third moment")
check(exp_bound(F(7),False)*v0>v,"variance grid")
err=n*u*(h/5+11*h*h/20)+(n*u+(u/v0+7)/2)*(h+F(".0008"))/6
check(err<F(".0072"),"Taylor allowance")
check(F(".7977")**2*F(22,7)<2,"pi bound")
check(v>F("2.827")**2,"terminal variance")
bayes=(F(".7977")*F("2.827")/(1+v)-err)/(2*exp_bound(n*b/(1-b)+v0/2,True))
check(bayes>F(".00223"),"adaptive risk floor")
print("adaptive excluded cap",n,"equal-prior error above .00223")

n=56000000
Y=F(".00111")
Z=F(".00112")
check(Y/(1-Y)<Z and (1-Y)*F("1.47e-7")/(1+Y)**2-F(".00002")**2>F("1.45e-7"),"log variance")
check(2*n*(F("2e-9")/Y**2)**2>50 and 2*n*(F(".00001")/(2*Z))**2>50,"concentration")
check(n*F(".00001")>50,"positive drift")
var=n*F("1.45e-7")
check(1-(20*Z)**2/12>F(".9999") and 1-(2000*Z)**2/12>F(".5"),"Fourier bands")
check(F(".141")**2*2*F("3.14")*F(".9999")*var>1,"central density")
check(25*var>50 and 2100/exp_bound(F(50),False)<F(".001"),"outer integrals")
check(exp_bound(F(8),False)>2800 and F(".8")/4/2800<F(".0001"),"smoothing tail")
risk=F(".142")/F(".9999")/exp_bound(n*F("7.6e-8")-F(".04"),False)+2/exp_bound(F(50),False)
check(risk<F(".0021"),"stationary error upper bound")
print("stationary sufficient cap",n,"each error below .0021")
print("PASS adaptive and stationary margins")
