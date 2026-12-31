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

rows=tab(D('8.5'))[:2]
B=[r[2:] for r in rows]
c=[r[1] for r in rows]
g=D('.95')
p=[D('.0005')+g*k for k in c]
I=solve(B)
res=max(sum(abs(dot(r,col)-D(i==j)) for j,col in enumerate(zip(*B))) for i,r in enumerate(I))
op=max(sum(map(abs,r)) for r in I)
assert res<D('1e-35')
M=op/(1-2*eps*op-res)
assert 2*eps*op+res<1
radius=[D('.002'),D('.001')]
bnd=[D('.0004')+r+D('.039')*k+eps for k,r in zip(c,radius)]
print('inverse, support',M,D(2).sqrt()*M*max(bnd)/D('.911'))
assert D(2).sqrt()*M*max(bnd)<D('.91')
assert norm(B[0])+2*eps<D('.0076')
assert D('.01033')<p[0]-eps and p[0]+eps<D('.01035')
assert D('.01')<p[1]-eps and p[1]+eps<D('.012')
# Posterior variance under tilt p(1-p): ratio of min to max density
lo,hi=D('.0083'),D('.0124')
var=radius[0]**2/3
tilted=lo*(1-hi)/hi*var
gap=lo*(1-hi)/2*(tilted/hi)**2*var/D('.0076')**2
print('gap floor',gap)
assert gap>D('1e-13')
W=[[v/g for v in r] for r in I]
s=[sum(r)*D('.0005') for r in W]
t=[dot(r,c)*D('.049') for r in W]
noise=sum(dot(r,r)*(u*(1-u)+3*eps)/n for r,u,n in zip(zip(*W),p,[48500,51500]))
err=3*eps*norm([sum(map(abs,r)) for r in W])+D('1e-30')
A=dot(s,s)
H=dot(t,t)+(D('.049')/g)**2
C=2*dot(s,t)
assert C>0
print('two rows',noise,A,H,C)
for k in [D('-.8'),D(-1)]:
    risk=noise+((A+H+C*k).sqrt()+err)**2
    print(k,risk)
    assert risk<D('.017')
