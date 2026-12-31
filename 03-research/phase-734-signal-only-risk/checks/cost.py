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
    for row in A+inv:print(*(round(float(w),6) for w in row))
    from math import sin,cos,pi,sqrt
    def risk(x,y):
        ans=0
        for i,(_,p,b,c) in enumerate(A):
            q=.001+.9*float(p+b*x+c*y)
            ans+=sqrt(q*(1-q)*((inv[2][i]-x*inv[1][i])**2+(inv[3][i]-y*inv[1][i])**2))/.9
        return ans
    print(max((risk(cos(t/20),sin(t/20)),t) for t in range(126)))
