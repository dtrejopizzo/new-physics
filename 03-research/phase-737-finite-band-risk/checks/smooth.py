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

# Product score on the centered input box. Conditional symmetry gives
# a common reciprocal envelope, with no assumption on the policy.
R=list(map(D,['.0005','.049','.636','.636']))
def transform(row):
    c=row[1]
    return D('.0005')+D('.95')*c,[r*x for r,x in zip(R,[1,c,*row[2:]])]
def proposal(w):
    data=[transform(r) for r in tab(w)]
    v=[p*(1-p) for p,a in data]
    U=[a for p,a in data]
    lam=D('1.3')
    weights=[D('.25')]*4
    for k in range(30):
        G=[[10*D(i==j)+sum(100000*lam*t*a[i]*a[j]/b for a,b,t in zip(U,v,weights)) for j in range(4)] for i in range(4)]
        B=solve(G)
        H=[r[2:] for r in B]
        weights=[t*(sum(dot(a,c)**2 for c in zip(*H))/b).sqrt() for t,a,b in zip(weights,U,v)]
        total=sum(weights)
        weights=[t/total for t in weights]
    return [[x.quantize(D('1e-13')) for x in r] for r in H]
def bound(a,b):
    H=proposal((a+b)/2)
    assert max(abs(x) for row in H for x in row)<2 and min(H[2][0],H[3][1])>0
    err=eps+(b-a)**2/32
    T=[]
    for row in tab(a)+tab(b):
        p,r=transform(row)
        upper=norm([dot(r,c) for c in zip(*H)])+err*(2*R[1]*norm(H[1])+R[2]*(norm(H[2])+norm(H[3])))
        # use minimum of two endpoint affine means with a constant error
        T.append((upper**2,p-3*err,r))
    # convex reciprocal variance on reflected half axes, conditional E|s|=5/16
    penalty=D(0)
    for signs in product([-1,0,1],repeat=4):
        vals=[]
        for num,p,r in T:
            q=p+dot(r,signs)
            if q<D('.000001'):return D(0)
            vals.append(num/(q*(1-q)))
        k=signs.count(0)
        penalty+=max(vals)*D(22)**k*5**(4-k)/32**4
    linear=R[2]/D('.95')*(H[2][0]+H[3][1])
    den=10*sum(dot(r,r) for r in H)+100000*penalty
    assert den>D('1e-8') and linear>0
    return linear**2/den
stats=[]
def cover(a,b,depth=0):
    x=bound(a,b)
    if x>D(".008") and depth>=5:
        stats.append((x,depth));return
    assert depth<11,(a,b,x)
    cover(a,(a+b)/2,depth+1)
    cover((a+b)/2,b,depth+1)
for i in range(-10,10):
    start=len(stats)
    cover(D(i),D(i+1))
    print(i,min(x for x,d in stats[start:]))
print('floor',len(stats),min(stats),max(d for x,d in stats))
# Upper bound on the best constant-score certificate with a product prior.
base=tab(D('8.25'))[:3]
counts=[44000,44000,12000]
ceils=[]
def ceiling(x,y,h,depth):
    if max(0,abs(x)-h)**2+max(0,abs(y)-h)**2>1:return
    r=[D('.0005'),D('.05'),1-max(0,abs(x)-h),1-max(0,abs(y)-h)]
    V=[v*v/D('9.86') for v in r]
    A=[[1,a+x*b+y*c,b,c] for _,a,b,c in base]
    dv=[h*(abs(b)+abs(c))+3*eps for _,a,b,c in A]
    p=[D('.001')+row[1]+d for row,d in zip(A,dv)]
    assert min(p)>0
    C=[[sum(v*t*u for v,t,u in zip(V,a,b))+(p[i]/counts[i] if i==j else 0) for j,b in enumerate(A)] for i,a in enumerate(A)]
    B=solve(C)
    W=[[sum(v[k]*V[k]*w for v,w in zip(A,c)).quantize(D('1e-9')) for c in zip(*B)] for k in (2,3)]
    assert max(abs(t) for row in W for t in row)<10000
    risk=sum(dot(c,c)*u/n for c,u,n in zip(zip(*W),p,counts))
    for j,v in enumerate(V):
        residual=[abs(D(j==i+2)-dot(w,[a[j] for a in A])) for i,w in enumerate(W)]
        error=[0,0,0] if j==0 else dv if j==1 else [eps]*3
        risk+=v*sum((a+dot(list(map(abs,w)),error))**2 for a,w in zip(residual,W))
    if risk<D('.01695')*D('.81'):
        ceils.append((risk/D('.81'),depth));return
    assert depth<12,(x,y,risk/D('.81'))
    for i,j in product([-1,1],repeat=2):ceiling(x+i*h/2,y+j*h/2,h/2,depth+1)
ceiling(D(0),D(0),D(1),0)
print('ceiling',len(ceils),max(ceils),max(d for v,d in ceils))
assert len(stats)==640 and all(d==5 for _,d in stats)
assert min(x for x,d in stats[:512])>D('.017264')
assert min(x for x,d in stats)>D('.009108')
assert max(x for x,d in ceils)<D('.016943')
assert D('.9998')*D('.017263')>D('.017256')
assert D('.017022')*max(D(n)/m for n,m in zip([28630,34030,29380,7960],[28242,33571,28984,7853]))<D('.017256')
assert D('.017263')*D('.971')+D('.009107')*D('.029')>D('.017022')
