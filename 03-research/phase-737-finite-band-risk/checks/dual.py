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

signs=list(product([-1,1],repeat=4))
m=D('.48')
radii=list(map(D,['.00049','.049','.18','.18']))
def transform(row):
    c=row[1]+m*(row[2]-row[3])
    return D('.0005')+D('.95')*c,[s*x for s,x in zip(radii,[1,c,*row[2:]])]
def proposal(w):
    data=[transform(r) for r in tab(w)]
    v=[p*(1-p) for p,a in data]
    U=[a for p,a in data]
    lam=sum(max(v[i]/(q*(1-q)) for i,(p,a) in enumerate(data) for q in [p+dot(a,s)]) for s in signs)/16
    weights=[D('.25')]*4
    for k in range(40):
        G=[[D(i==j)+sum(100000*lam*t*a[i]*a[j]/b for a,b,t in zip(U,v,weights)) for j in range(4)] for i in range(4)]
        B=solve(G)
        H=[r[2:] for r in B]
        weights=[t*(sum(dot(a,c)**2 for c in zip(*H))/b).sqrt() for t,a,b in zip(weights,U,v)]
        total=sum(weights)
        weights=[t/total for t in weights]
    return [[x.quantize(D('1e-13')) for x in r] for r in H]
def bound(a,b):
    H=proposal((a+b)/2)
    assert max(abs(x) for r in H for x in r)<2
    err=eps+(b-a)**2/32
    penalty=[D(0)]*16
    for row in tab(a)+tab(b):
        p,r=transform(row)
        upper=norm([dot(r,c) for c in zip(*H)])+err*(2*radii[1]*norm(H[1])+radii[2]*(norm(H[2])+norm(H[3])))
        upper+=D('.001')*sum(abs(t)*norm(v) for t,v in zip(r,H))
        for i,s in enumerate(signs):
            q=p+dot(r,s)-3*err-D('.001')*sum(map(abs,r))
            if q<D('.000001') or q>D('.3'):return D(0),D(0)
            penalty[i]=max(penalty[i],upper**2/(q*(1-q)))
    linear=D('.999')*radii[2]/D('.95')*(H[2][0]+H[3][1])
    den=sum(dot(r,r) for r in H)+6250*sum(penalty)
    assert den>D('1e-8') and linear>0
    assert H[2][0]>0 and H[3][1]>0
    return linear**2/den,linear*sum(dot(r,r) for r in H).sqrt()/den
stats=[]
def cover(a,b,depth=0):
    x,y=bound(a,b)
    if x>D('.0181'):
        stats.append((x,y,depth));return
    assert depth<14,(a,b,x,y)
    cover(a,(a+b)/2,depth+1)
    cover((a+b)/2,b,depth+1)
for i in range(-10,10):cover(D(i),D(i+1))
print(len(stats),min(x for x,y,d in stats),max(y for x,y,d in stats),max(d for x,y,d in stats))
assert min(x for x,y,d in stats)>D('.01813')
assert max(y for x,y,d in stats)<D('.210')
assert D('.01813')*D('.99')>D('.0179')
assert D('.01813')-D('.420')*D('.00263')>D('.017022')
# Explicit nonlinear mean along offset: probability of no clicks on 900 trials.
# Compare endpoint derivative average to secant in the normalized offset.
def mismatch(p,h,n):
    return n*h*((1-p-h)**(n-1)+(1-p+h)**(n-1)) - ((1-p+h)**n-(1-p-h)**n)
p,r=transform(tab(D(10))[3])
worst=D(0)
for s in product([-1,1],repeat=3):
    q=p+dot(r[1:],s)+3*eps+D('.001')*sum(map(abs,r[1:]))
    assert D('.0001')<q<D('.1')
    worst+=mismatch(q,D('.999')*r[0],900)/8
print('nonlinear defect floor',worst)
