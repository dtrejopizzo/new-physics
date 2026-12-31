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
def vec(s):return list(map(D,s.split()))
C=vec('.0005 .9495 .7185 -.04694')
V=vec('.00000714 .0495 -.10398 .03514')
U=vec('.0000351 0 .0261 .33706')
for s,t in product([-1,1],repeat=2):
    d,g,x,y=[c+s*v+t*u for c,v,u in zip(C,V,U)]
    assert 0<=d<=D('.001') and g>=D('.9') and d+g<=1 and x*x+y*y<g*g
def size(v):return sum(map(abs,v[1:]))
def bound(l,r,b,K=16):
    E=eps+(r-l)**2/32
    a=1-abs(b)
    W=[v+b*u for v,u in zip(V,U)]
    g,h=C[1],V[1]
    e=[(g*w-h*c)/(g*g-h*h) for w,c in zip(W[2:],C[2:])]
    m=norm(e)
    e=[x/m for x in e]
    y=dot([-e[1],e[0]],U[2:])
    slope=h*dot(e,U[2:])/(g*g-h*h)
    rows=[(dot(R,C),dot(R,V),dot(R,U),abs(dot(R,W))+E*size(W),abs(dot(R,U))+E*size(U)) for R in tab(l)+tab(r)]
    L=D(0)
    for i in range(K):
        t=a*(2*i+1-K)/K
        q=D(0)
        for p,v,u,H,B in rows:
            P=p+t*u-abs(u)*a/K-3*E
            assert P>D('.0001') and H<D('.099')*P
            q=max(q,H*H/(P*(1-P)))
        z=m-t*slope-abs(slope)*a/K
        assert z>0
        L+=a/K*z*z*(1-D('.502')*q)**200000
    for s in [-1,1]:
        info=D(0)
        for p,v,u,H,B in rows:
            P=p+s*v-abs(u)-3*E
            assert P>D('.0001')
            info=max(info,100000*B*B/(P*(1-P)))
        L+=(D('.85')*y/(g+s*h))**2/(D('.8')*info+D(10)/3)/2
        # The unmatched interval within each sign has half-width |b|.
        L+=abs(b)**3*(dot(e,U[2:])/(g+s*h))**2*4/9/(8*info*b*b/15+D(4)/3)/2
    return L
for start,end,values in [(-100,475,[-900,-840,-762,-698,-644,-608,-562,-528,-498,-474,-454,-440,-428,-422,-420,-422,-430,-446,-470,-508,-570,-672,-786,-768]),(550,1000,[732,494,318,220,158,116,86,64,46,32,20,12,4,-2,-8,-12,-16,-18,-20])]:
    results=[]
    for i in range(start,end):
        j,k=divmod(i-start,25)
        b=(values[j]*(49-2*k)+values[j+1]*(2*k+1))/D(50000)
        if i < -80:continue
        v=bound(D(i)/100,D(i+1)/100,b)
        results.append((v,i))
    print(min(i for v,i in results),end,min(results))
    assert min(results)[0]>D('.0171')
def plain(l,r):
    E=eps+(r-l)**2/32
    L=D(0)
    for s in [-1,1]:
        info=D(0)
        for R in tab(l)+tab(r):
            P=dot(R,C)+s*dot(R,V)-abs(dot(R,U))-3*E
            assert P>D('.0001')
            B=abs(dot(R,U))+size(U)*E
            info=max(info,100000*B*B/(P*(1-P)))
        L+=dot(U[2:],U[2:])/(C[1]+s*V[1])**2*4/9/(8*info/15+D(4)/3)/2
    return L
for a,b in [(-1000,-248),(475,550),(-248,-80)]:
    Z=[(plain(D(i)/100,D(i+1)/100),i) for i in range(a,b)]
    print(a,b,min(Z))
    assert min(Z)[0]>(D('.0043') if a==-248 else D('.0171'))
