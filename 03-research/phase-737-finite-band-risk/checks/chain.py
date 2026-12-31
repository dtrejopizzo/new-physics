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
raw=list(map(D,'5.37582 5.948376 9.738817 9.947609 8.419015 -3.168186 -2.25386 .595778 2.794339 1.769439 -2.255512 .553248'.split()))
bank=[]
width=list(map(D,['.000003','.000003','.00010','.00010']))
for i in range(4):
    x=[raw[i]/10000,D('.99899' if i%2 else '.90001'),sum(raw[4:6+2*i:2])/10,sum(raw[5:6+2*i:2])/10]
    for s in product([-1,1],repeat=4):
        d,g,a,b=[v+t*w for v,t,w in zip(x,s,width)]
        assert 0<d<D('.001') and D('.9')<g and d+g<D('.999999') and norm([a,b])+D('.00001')<g
    bank.append((x,[v/x[1] for v in x[2:]]))
print([x for x,z in bank],flush=True)
def pair(i,j,a,b):
    x,z=bank[i]
    y,u=bank[j]
    v=[s-t for s,t in zip(x,y)]
    er=eps+(b-a)**2/32
    q=D(0)
    for r in tab(a)+tab(b):
        delta=dot(list(map(abs,r)),width)+er*sum(width[1:])
        p=dot(r,[(s+t)/2 for s,t in zip(x,y)])-delta-er*D(3)
        h=(abs(dot(r,v))+er*sum(map(abs,v[1:])))/2
        if p<D('.0001') or h>D('.099')*p:return D(0)
        q=max(q,h*h/(p*(1-p)))
    sep=norm([s-t for s,t in zip(z,u)])/2-(norm(width[2:])+width[1])/D('.9')
    assert sep>D(0)
    return sep**2*(1-D('.502')*q)**200000
def bound(a,b,mode):
    if mode==0:return D('.6')*pair(1,2,a,b)
    return D('.48')*(pair(0,1,a,b)+pair(2,3,a,b))
for mode in range(2):
    score=min(bound(D(i)/100,D(i+1)/100,mode) for i in range(100+800*mode,200+800*mode))
    print('minimum',score)
    assert score>D('.01729')
def cells(start):return [(D(i)/100,D(i+1)/100) for i in range(start*100,start*100+100)]
adaptive=D('.48')*sum(min(pair(i,i+1,a,b) for a,b in cells(9)) for i in [0,2])
print('adaptive',adaptive)
def ceiling(i,j,w):
    x,z=bank[i]
    y,u=bank[j]
    rho=D(1)
    for r in tab(D(w)):
        err=3*eps+dot(list(map(abs,r)),width)+eps*sum(width[1:])
        p,q=sorted([dot(r,x),dot(r,y)])
        assert err<p<=q<1-err
        if q-p<=2*err:continue
        p+=err
        q-=err
        rho=min(rho,(p*q).sqrt()+((1-p)*(1-q)).sqrt())
    return (norm([s-t for s,t in zip(z,u)])/2+(norm(width[2:])+width[1])/D('.9'))**2*rho**200000
for i in range(4):
    for j in range(i+1):
        print('edge',i,j,D('.39')*ceiling(i,j,2)+D('.61')*ceiling(i,j,10))
assert adaptive>D('.01718')
def cap(i,j):return D('.39')*ceiling(i,j,2)+D('.61')*ceiling(i,j,10)
def direction(i):
    f=[(x-y)/2 for x,y in zip(bank[i][1],bank[i+1][1])]
    assert norm(f)<D('.21')
    return [x/norm(f) for x in f]
assert (norm(width[2:])+width[1])/D('.9')<D('.000161')
assert max(cap(i,j) for i in range(4) for j in range(i+1) if i-j!=1)<D('.00011')
assert max(cap(i,j) for i in range(4) for j in range(i+1))<D('.01165')
C=[cap(i+1,i) for i in range(3)]
F=[direction(i) for i in range(3)]
def trace(i):
    a,b=C[i:i+2]
    return (a+b+((a+b)**2-4*a*b*dot(F[i],F[i+1])**2).sqrt())/2
dual=D('.2')*(C[0]+C[2])+D('.3')*(trace(0)+trace(1))+D('.00022')
print('dual',dual)
assert dual<D('.017')
for lost,lim in [(250,'.01716'),(450,'.01727')]:
    base=[28630,34030,29380,7960]
    kept=[(v*(100000-3*lost)+99999)//100000 for v in base]
    kept[0]-=sum(kept)+3*lost-100000
    cost=D('.017022')*max(D(n)/m for n,m in zip(base,kept))
    print(lost,kept,cost)
    assert cost<D(lim)
R=tab(D('-5.5'))[2:]
W=[list(map(D,s.split())) for s in ['-30.96260 26.28242','-4.31418 159.80853']]
off=list(map(D,['3.58360637','-1.06370672']))
counts=[38808,61192]
err=[3*eps+dot(list(map(abs,r)),width) for r in R]
for x,z in bank:
    p=[dot(r,x) for r in R]
    bias=norm([b+dot(row,p)-v for b,row,v in zip(off,W,z)])
    bias+=norm([dot(list(map(abs,row)),err) for row in W])+D('.000161')
    assert all(0<m+e<D('.2') for m,e in zip(p,err))
    var=sum(dot(c,c)*(m+e)*(1-m-e)/n for c,m,e,n in zip(zip(*W),p,err,counts))
    print('outside',var+bias**2)
    assert var+bias**2<D('.0152')
