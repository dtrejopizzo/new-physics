from decimal import Decimal as D, getcontext
getcontext().prec=48
N=8000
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
eps=D('.000005')
A=[tab(D(w))[2] for w in [-10,'3.25','8.25']]
W=[[v/D('.955') for v in r] for r in solve([r[1:] for r in A])[1:]]
assert all(abs(sum(x*a[j] for x,a in zip(r,A))-D(i==j)/D('.955'))<D('1e-30') for i,r in enumerate(W,2) for j in range(1,4))
assert all(abs(x)<1000 for r in W for x in r)
T=[sum(x*x for x in col)/n for col,n in zip(zip(*W),[25000,42000,33000])]
def norm(v):return sum(x*x for x in v).sqrt()
loss=[]
for eta,s in product([D('.9'),D(1)],[-1,1]):
    b=eta/D('.955')-1
    u=[s*D('.0005')*sum(r) for r in W]
    cost=sum(t*(D('.001')+eta*a[1]+3*eps) for t,a in zip(T,A))
    cost+=b*b+norm(u)**2+norm([2*b*x+eta*sum(t*a[i] for t,a in zip(T,A)) for i,x in enumerate(u,2)])
    loss.append((cost.sqrt()+3*eps*norm([sum(map(abs,r)) for r in W]))**2)
print('upper',max(loss),flush=True)
assert max(loss)<D('.021064')
def certify(a,b,v,l):
    if abs(v[0])>D('.0005') or abs(v[1])>D('.049') or norm(v[2:])+l>D('.89'):return False
    er=eps+(b-a)**2/32
    q=D(0)
    for R in (tab(a),tab(b)):
        for r in R:
            p=D('.0005')+D('.95')*(r[1]-er)-l*(sum(x*y for x,y in zip(r[2:],v[2:]))/norm(v[2:])+D('1.42')*er)
            h=abs(sum(x*y for x,y in zip(v,r)))+er*sum(map(abs,v[1:]))
            if p<D('.00041') or h>D('.0399')*p:return False
            q=max(q,h*h/(p*(1-p)))
    return q<D('.0001') and (1-D('.501')*q)**200000*(norm(v[2:])+l*v[1]/D(".95"))**2>D('.02201')*D('.95')**2
leaves=[]
def cover(a,b,depth=0):
    R=tab((a+b)/2)
    for signs in product([-1,1],repeat=3):
        M=[]
        for r,s in zip(R,(1,)+signs):
            p=D('.0005')+D('.95')*r[1]
            M.append([D(1),*r[2:],s*(p*(1-p)).sqrt()])
        B=solve(M)
        if not B:continue
        d,x,y=[-sum(w*r[1] for w,r in zip(line,R))*D('.049') for line in B[:3]]
        scale=max(D(1),abs(d)*2001,norm([x,y])/D('.88'))
        v=[(w/scale).quantize(D('1e-12')) for w in (d,D('.049'),x,y)]
        if any(certify(a,b,v,l) for l in [D(0),D(".45"),D(".65")]):break
    else:
        assert depth<16,(a,b)
        cover(a,(a+b)/2,depth+1)
        cover((a+b)/2,b,depth+1)
        return
    leaves.append(depth)
cover(D(-10),D('7'))
print(len(leaves),max(leaves))
