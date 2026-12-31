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
from fractions import Fraction as F
def vec(s):return list(map(F,s.split()))
C=vec('.0006 .9495 .55 -.1')
V=vec('.00004 .04949 -.11 .035')
U=vec('.00022 0 .05 .45')
T=[[c+s*v+t*u for c,v,u in zip(C,V,U)] for s,t in product([-1,1],repeat=2)]
for d,g,x,y in T:
    assert 0<=d<=F('.001') and g>=F('.9') and d+g<=1 and x*x+y*y<g*g
Z=[[x/g,y/g] for d,g,x,y in T]
def mean(a):return sum(a)/4
def inner(a,b):
    return mean([x*y for x,y in zip(a,b)])-sum((a[j]-a[j+1])*(b[j]-b[j+1]) for j in (0,2))/12
def centered(a):return [x-mean(a) for x in a]
def screen(w,idx,n,W):
    assert sum(n)==100000
    P=[[dot(list(map(F,tab(D(w))[j])),a) for a in T] for j in idx]
    e=3*F(eps)
    R=[]
    for z,b in zip(zip(*Z),W):
        R.append(centered([x-dot(b,p) for x,p in zip(z,zip(*P))]))
    L=sum(2*inner(r,z)-inner(r,r) for r,z in zip(R,zip(*Z)))
    for p,k in zip(P,n):
        h=mean(p)-inner(p,p)-e
        assert h>0
        L-=k*sum((abs(inner(r,p))+e*max(map(abs,r)))**2 for r in R)/h
    print(w,idx,'floor in millionths',int(L*10**6))
    assert L>F('.017022')
screen('-10',[2],[100000],[[-28],[10]])
screen('-5.5',[2,3],[38808,61192],[[-29,10],[-11,302]])
screen('8.5',[0,1,2],[43000,44000,13000],[vec('-76.618 75.497 17.527'),vec('-71.412 -49.255 -27.292')])
screen('8.5',[0,1],[48500,51500],[vec('-51.22 102.361'),vec('-115.654 -79.027')])
bound=max(abs(dot(list(map(F,row)),U)) for i in range(-100,101) for row in tab(D(i)/10))+(F(eps)+F(1,3200))/2
print('slope ceiling millionths',int(bound*10**6)+1)
assert bound<F('.0085')
rho=F('6/5')
a=(rho+1/rho)/2
M=9*(1+F('.017')*(a-1))**100000
assert 4*M/rho**320/(rho-1)<F('1e-8')
print('nodes per strip 161, error < 1e-8')
