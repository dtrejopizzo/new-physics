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
W=[[D(x) for x in r.split()] for r in ['-35.04123 45.38603 44.31678 -29.94925','-1.46730 32.60461 -37.18047 -10.43056']]
u=[D('.257853'),D('-.261830')]
T=[dot(c,c)/n for c,n in zip(zip(*W),[28630,34030,29380,7960])]
risk=D(0)
for i in range(-128,129):
    t=D(i)/128
    for s in [-1,1]:
        z=[D('1.0001')*s*y/(1+t*t) for y in (1-t*t,2*t)]
        for d,g in product([D(0),D('.001')],[D('.9'),D(1)]):
            p=[d+g*dot(a[1:],[1,*z]) for a in A]
            var=sum(ti*(pi*(1-2*a[1])+a[1]**2+3*eps) for ti,pi,a in zip(T,p,A))
            bias=[ui+dot(r,p)-zi for r,ui,zi in zip(W,u,z)]
            risk=max(risk,var+dot(bias,bias))
upper=(risk.sqrt()+3*eps*norm([sum(map(abs,r)) for r in W]))**2
print('upper',upper,flush=True)
assert upper<D('.018')
raw="""
-0.72584 -0.66852 -2.24517 0.58624 -1.55004 0.7741 0.61912
0.30758 -1.09699 0.28424 -1.56005 -0.42272 -0.7389 0.7603
0.30432 -1.10142 0.28233 -1.54619 -0.45146 -0.74073 0.75679
0.2946 -1.07551 0.29671 -1.48662 -0.36269 -0.67528 0.76795
0.31349 -1.08138 0.30573 -1.51722 -0.39618 -0.68435 0.76462
0.33939 -1.06082 0.3267 -1.58183 -0.38121 -0.69213 0.76926
0.24547 -1.04457 0.33732 -1.49602 -0.38883 -0.6568 0.77001
-0.07755 -0.18472 0.85454 2.54313 -1.01972 -0.19676 0.80373
-0.07747 -0.17907 0.89792 2.32846 -1.0007 -0.24816 0.79725
-0.099 -0.18014 0.93962 2.46122 -0.96993 -0.22816 0.79427
-0.17563 -0.19403 0.96364 2.65328 -0.92952 -0.189 0.79603
-0.16118 -0.19144 1.04503 2.5937 -0.88375 -0.18471 0.78672
-0.2166 -0.19918 1.12047 2.561 -0.87602 -0.21184 0.7756
-0.13346 -0.18391 1.27027 2.61092 -0.84234 -0.20229 0.75904
-0.06346 -0.1716 1.45493 2.85506 -0.87344 -0.2028 0.73818
-0.177511 -0.185846 0.885794 2.003024 -1.025807 -0.212112 0.802708
0.072947 -0.33526 0.812642 1.735786 -0.947121 -0.201679 0.789288
"""
bank=[]
for line in raw.strip().splitlines():
    d,x,y,h,k,j,l=map(D,line.split())
    n=norm([x,y])
    e=[x/n,y/n]
    v=[d/10000,D('.04949'),x/10,y/10]
    u=[h/10000,D(0),k/10,j/10]
    c=[D('.0005'),D('.9495'),-l*e[0],-l*e[1]]
    for s,t in product([-1,1],repeat=2):
        a,b,m,o=[ci+s*vi+t*ui for ci,vi,ui in zip(c,v,u)]
        assert 0<a<D('.001') and D('.9')<b and a+b<1 and norm([m,o])+D('.000001')<b
    pairs=[]
    for contrast,other,axis in [(v,u,e),(u,v,[-e[1],e[0]])]:
        for s in [-1,1]:
            center=[ci+s*oi for ci,oi in zip(c,other)]
            a,b=center[1],contrast[1]
            gap=dot(axis,[a*vi-b*ci for vi,ci in zip(contrast[2:],center[2:])])/(a*a-b*b)
            pairs.append((center,contrast,gap*gap))
    bank.append(pairs)
def lower(a,b,pairs):
    er=eps+(b-a)**2/32
    val=D(0)
    for center,v,gap in pairs:
        q=D(0)
        for r in tab(a)+tab(b):
            p=dot(center,r)-er*sum(map(abs,center[1:]))
            h=abs(dot(v,r))+er*sum(map(abs,v[1:]))
            if p<D('.0001') or h>D('.099')*p:return D(0)
            q=max(q,h*h/(p*(1-p)))
        val+=gap*(1-D('.502')*q)**200000/2
    return val
def mix(a,b):
    return D('.203')*lower(a,b,bank[0])+D('.797')*lower(a,b,bank[1])
for w in [D(0),D(10)]:
    print('mixture',w,mix(w,w))
    assert mix(w,w)>D('.01718')
small=min(mix(D(i)/10000,D(i+1)/10000) for i in [*range(-10,10),*range(99990,100000)])
print('two windows',small)
assert small>D('.01716')
wide=min(lower(D(i)/100,D(i+1)/100,bank[-2]) for i in range(800,1000))
print('high band',wide)
assert wide>D('.01802')
ceiling=max(lower(D(2),D(2),p) for p in bank)
print('bank limitation',ceiling)
assert ceiling<D('.00339')
for per,cap in [(200,'.01713'),(1300,'.01773'),(1500,'.0179')]:
    counts=[28630,34030,29380,7960]
    kept=[(n*(100000-3*per)+99999)//100000 for n in counts]
    kept[0]-=sum(kept)+3*per-100000
    assert sum(kept)+3*per==100000 and min(kept)>0
    cost=upper*max(D(n)/m for n,m in zip(counts,kept))
    print('slots',per,kept,cost)
    assert cost<D(cap)
