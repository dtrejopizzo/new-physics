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

rows=tab(D('8.5'))[:3]
g=D('.95')
W=[list(map(D,r.split())) for r in ['-95.92121522 136.91501731 16.69017797','-112.74594689 43.37285434 -21.32727774']]
counts=[43000,44000,13000]
c=[r[1] for r in rows]
p=[D('.0005')+g*x for x in c]
T=[dot(w,w)/n for w,n in zip(zip(*W),counts)]
U=[sum(w) for w in W]
V=[dot(w,c) for w in W]
bias=norm([dot(w,b)-D(i==j)/g for i,w in enumerate(W) for j,b in enumerate(list(zip(*rows))[2:])])
bias+=3*eps*norm([sum(map(abs,w)) for w in W])
# unconditional target moment constraints
noise=sum(t*(m*(1-m)+3*eps) for t,m in zip(T,p))
A=dot(U,U)*D('.0005')**2
B=(dot(V,V)+1/g**2)*D('.049')**2
C=2*dot(U,V)*D('.0005')*D('.049')
print('nominal means',p)
print('error',bias,'noise',noise,'coefficients',A,B,C)
def risk(q):
    v=(A+B)*q
    return noise+(v.sqrt()+bias)**2
for q in [D(1)/7,D(1)/3,D('.4')]:
    print('moment cap',q,risk(q))
print('critical',(((D('.017022')-noise).sqrt()-bias)**2)/(A+B))
print('joint cost threshold',((D('.017022')-noise).sqrt()-bias)**2)
assert all(m>D('.001') and m<D('.2') for m in p)
assert sum(counts)==100000
assert bias<D('.000368') and noise<D('.012021')
assert risk(D(1)/7)<D('.01377') and risk(D(1)/3)<D('.016076')
assert risk(D('.4'))<D('.016882')
assert ((D('.017022')-noise).sqrt()-bias)**2>D('.004949')
assert (A+B)*D('.411')<D('.004949')
assert (A+B)/3+C*D('.109')<D('.004949')
F=tab(D('8.5'))
inverse=solve(F)
err=max(sum(abs(dot(r,col)-D(i==j)) for j,col in enumerate(zip(*F))) for i,r in enumerate(inverse))
factor=3*eps*max(sum(map(abs,r)) for r in inverse)
print('rank check',err,factor)
assert err<D('1e-30') and factor<D('.99')
