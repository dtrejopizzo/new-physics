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
from itertools import combinations
bank=[[1,m-mode*delta,x,(-1)**mode*y] for mode in (0,1) for m,delta,x,y in rows[:4]]
results=[]
for idx in combinations(range(8),4):
    A=[bank[j] for j in idx]
    z=det(A)
    inv=[[(-1)**(i+j)*det([r[:j]+r[j+1:] for r in A[:i]+A[i+1:]])/z for i in range(4)] for j in range(4)]
    from math import isqrt
    def up(q):return F(isqrt(q.numerator*10**16//q.denominator)+1,10**8)
    def down(q):return up(q)-F(1,10**8)
    eps=F(15,10**8)
    norm=max(sum(map(abs,row)) for row in inv)
    err=eps*norm**2/(1-eps*norm)
    assert eps*norm<1
    upper=lower=0
    for i,(_,c,b,d) in enumerate(A):
        p=F('.001')+F('.9')*(c+up(b*b+d*d)+eps)
        upper+=up(p*(1-p))*(up(inv[2][i]**2+inv[3][i]**2)+abs(inv[1][i])+3*err)/F('.9')
        t=F('.707')*(1 if idx[0]==0 else -1)
        p=F('.001')+F('.9')*(c+F('.707')*b+t*d-eps)
        length=down((inv[2][i]-F('.707')*inv[1][i])**2+(inv[3][i]-t*inv[1][i])**2)
        lower+=down(p*(1-p))*(length-3*err)/F('.9')
    if idx in [(0,1,2,3),(4,5,6,7)]:
        print(idx,'pure lower floor',lower//1)
        assert lower>(813 if idx[0]==0 else 1295)
        # Centered perturbation in observable coordinates
        weights=[]
        for _,c,b,d in A:
            mean=F('.0005')+F('.95')*(c+F('.5')*(b+d*(1 if idx[0]==0 else -1))-eps)
            weights.append(down(mean*(1-mean)))
            assert mean>F('.002')
        sizes=[sum((abs(x)+err)*w for x,w in zip(r,weights)) for r in inv]
        witness=sum((abs(x-F(".5")*(1 if idx[0]==0 else -1)*y)-2*err)*w for x,y,w in zip(inv[3],inv[1],weights))
        print('witness floor',witness//1,'box ceilings',[-(-x//1) for x in sizes])
        assert sizes[0]<5 and sizes[1]<500 and max(sizes)<510
        assert witness>560
    if idx==(0,4,5,7):
        assert upper<85
        vx=vg=0
        for j,(_,c,b,d) in enumerate(A):
            rate=[16,32,36,16][j]
            noise=(F('.001')+c+up(b*b+d*d)+eps)*100/rate
            vx+=noise*((abs(inv[2][j])+err)**2+(abs(inv[3][j])+err)**2)
            vg+=noise*(abs(inv[1][j])+err)**2
        bound=((up(vx)+up(vg))/F('.9'))**2
        print('scaled finite upper ceiling',-(-bound//1))
        assert bound<9003
    results.append((upper,idx))
for val,idx in sorted(results)[:6]:
    print(idx,'upper ceiling',-(-val//1))
    # end of ranking
assert F(813,85)**2>91 and F(1295,85)**2>232
a=F('.19')
assert a*a*560**2*(1-a*a)**2>10500
assert F(9003*4000000,4000000-25)<9004
print("finite comparison from 4000000 shots")
