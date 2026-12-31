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
    B=[r+[D(i==j) for j in range(4)] for i,r in enumerate(A)]
    for i in range(4):
        pivot=max(range(i,4),key=lambda j:abs(B[j][i]))
        B[pivot],B[i]=B[i],B[pivot]
        if abs(B[i][i])<D('1e-30'):return None
        B[i]=[v/B[i][i] for v in B[i]]
        for j in range(4):
            if j!=i:B[j]=[a-B[j][i]*b for a,b in zip(B[j],B[i])]
    return [r[4:] for r in B]
from functools import lru_cache
@lru_cache(None)
def tab(w):
    return rows(w)
def witness(A):
    B=solve(A)
    if B is None:
        return [D(0),D(0),D(0),D(165)]
    ps=[D('.0005')+D('.95')*r[1] for r in A]
    std=[(p*(1-p)).sqrt() for p in ps]
    r=max(B[2:],key=lambda v:sum(abs(x)*s for x,s in zip(v,std)))
    b=[s if x>=0 else -s for x,s in zip(r,std)]
    v=[sum(x*y for x,y in zip(line,b)) for line in B]
    return [(x*D(165)/max(map(abs,v[2:]))).quantize(D('1e-9')) for x in v]
stats=[]
def cover(a,b,depth=0):
    m=(a+b)/2
    v=witness(tab(m))
    assert max(map(abs,v[2:]))==165
    error=D('0.000005')+(b-a)**2/8
    good=True
    for A in [tab(a),tab(b)]:
        for r in A:
            mean=D('.0005')+D('.95')*(r[1]-error)
            if mean<D('.0004') or mean>D('.4'):good=False;break
            bound=abs(sum(x*y for x,y in zip(v,r)))+error*sum(map(abs,v[1:]))
            if bound**2+D('1e-20')>=mean*(1-mean):good=False;break
    if not good:
        assert depth<18,(a,b,v)
        cover(a,m,depth+1)
        cover(m,b,depth+1)
    else:stats.append((depth,abs(v[0]),abs(v[1])))
cover(D(-10),D(10))
print(len(stats),[max(t) for t in zip(*stats)])
assert all(t[1]<D('.23') and t[2]<187 for t in stats)
from fractions import Fraction as F
K=10*(2300**2+(187**2+2*165**2)*625)
L=(165/F(95,100))**2
assert L/(F(25,16)+F(K,400000000))>9500
assert L>30100 and L/7225>F(416,100)
assert L*F(59,100)**2>10400
assert 1-F(51,100)+F(51,100)**2*(1-F(1,16000000))/2-F(51,100)**3/6>F(59,100)
print(K,L)
