from decimal import Decimal as D, getcontext
getcontext().prec=48
N=20000
pi=D('3.141592653589793238462643383279502884197169399')
def sc(x):
    s=c=D(1)
    for i in range(24,0,-1):
        s=1-x*x*s/(2*i*(2*i+1))
        c=1-x*x*c/(2*i*(2*i-1))
    return x*s,c
def ramp(t):
    return 4*(t+(-t).exp()-1) if t>0 else D(0)
pulses=range(6)
mom=[[D(0)]*45 for _ in pulses]
energy=[D(0)]*6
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
    bank=[left,right,pulse(0,6),pulse(4,6),(2*left+right)/3,(left+2*right)/3]
    for j in pulses:
        h=bank[j]
        w=h*(-energy[j]/2-h*h/(4*N)).exp()/N
        for k in range(45): mom[j][k]+=w*t**k
        energy[j]+=h*h/N
        for l,val in enumerate((f*c,f*s,g*c,g*s)):
            out[j][l]+=w*val
for e,row in zip(energy,out):
    print(*(str(x.quantize(D('.00000001'))) for x in [1-(-e).exp()]+row))
from fractions import Fraction as F
from math import comb,factorial
def det(A):
    if not A:return F(1)
    return sum((-1)**i*x*det([row[:i]+row[i+1:] for row in A[1:]]) for i,x in enumerate(A[0]))
rows=[]
for M,e,row in zip(mom,energy,out):
    lo=0
    for n in range(0,45,2):
        lo+=(-1)**(n//2)*10**(n+1)*sum((-1)**k*comb(n,k)*M[k]*M[n-k] for k in range(n+1))/factorial(n+1)
        if n==42:prev=lo
    assert abs(lo-prev)<D('1e-10')
    a,b,c,d=row
    assert a*a+b*b<D('.25')**2 and c*c+d*d<D('.25')**2
    mid=(1-(-e).exp()+a*a+b*b+c*c+d*d)/2
    rows.append([F(x.quantize(D('1e-12'))) for x in (mid,lo/(2*pi),a*c+b*d,a*d-b*c)])
for mode in [0,1]:
    A=[[1,m-mode*delta,x,y] for m,delta,x,y in rows[:4]]
    z=det(A)
    inv=[[(-1)**(i+j)*det([r[:j]+r[j+1:] for r in A[:i]+A[i+1:]])/z for i in range(4)] for j in range(4)]
    from math import isqrt
    def up(q):return F(isqrt(q.numerator*10**16//q.denominator)+1,10**8)
    def down(q):return up(q)-F(1,10**8)
    eps=F(15,10**8)
    norm=max(sum(map(abs,row)) for row in inv)
    err=eps*norm**2/(1-eps*norm)
    root=0
    for i,(_,c,b,d) in enumerate(A):
        if mode==0:
            p=F('.001')+F('.9')*(c+up(b*b+d*d)+eps)
            root+=up(p*(1-p))*(up(inv[2][i]**2+inv[3][i]**2)+abs(inv[1][i])+3*err)/F('.9')
        else:
            p=F('.001')+F('.9')*(c+(b+d)*F('.707')-eps)
            length=down(sum((inv[k][i]-F('.707')*inv[1][i])**2 for k in [2,3]))
            root+=down(p*(1-p))*(length-3*err)/F('.9')
    print(mode,'root floor',root//1)
    assert (root>1295 if mode else root<832)
    def transpose(X):return list(map(list,zip(*X)))
    def mul(X,Y):return [[sum(a*b for a,b in zip(r,c)) for c in transpose(Y)] for r in X]
    def inverse(X):
        t=det(X)
        return [[(-1)**(i+j)*det([r[:j]+r[j+1:] for r in X[:i]+X[i+1:]])/t for i in range(len(X))] for j in range(len(X))]
    B=[r[2:] for r in A]
    ns=[30000,30000,30000,10000]
    noise=[(F('.001')+c+up(b*b+d*d)+eps)/n for (_,c,b,d),n in zip(A,ns)]
    M=[[(noise[i] if i==j else 0)+F('.0005')**2+F('.05')**2*p[1]*q[1] for j,q in enumerate(A)] for i,p in enumerate(A)]
    T=mul(transpose(B),inverse(M))
    W=mul(inverse(mul(T,B)),T)
    assert mul(W,B)==[[1,0],[0,1]]
    var=sum(y*y*v for row in W for y,v in zip(row,noise))
    bias=max(up(sum(r[0]**2 for r in mul(W,[[x*F('.0005')+y*F('.05')*a[1]] for a in A]))) for x in [-1,1] for y in [-1,1])
    bias+=F('.05')+eps*up(sum(sum(map(abs,row))**2 for row in W))
    risk=(var+bias*bias)/F('.95')**2
    print("risk upper millionths",risk*10**6//1+1)
    assert risk<(F('.06053') if mode else F('.17715'))
assert F(1295,832)**2>F('2.42')
