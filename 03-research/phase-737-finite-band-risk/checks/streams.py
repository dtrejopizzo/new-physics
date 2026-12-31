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
from math import comb
def leg(x):
    a,b=D(0),D(1)
    for j in range(1,162):
        a,b=b,((2*j-1)*x*b-(j-1)*a)/j
    return a,b
def nodes():
    last=-D(1)
    for i in reversed(range(161)):
        x=sc(pi*(4*i+3)/646)[1]
        for _ in range(8):
            a,b=leg(x)
            x-=b*(1-x*x)/(161*(a-x*b))
        x=x.quantize(D('1e-22'))
        # Exact integer Legendre recurrence at enclosing endpoints.
        H=10**22
        X=int(x*H)
        def sign(Y):
            a,b=0,1
            for j in range(1,162):
                a,b=b,(2*j-1)*Y*b-(j-1)**2*H*H*a
            return b
        assert -H<X-1 and X+1<H and x-D('1e-22')>last
        last=x+D('1e-22')
        assert sign(X-1)*sign(X+1)<0
        # Bound each absolute value in integer units of 1e-16.
        a,b,den=0,1,1
        K=0
        for j in range(1,162):
            K+=(2*j-1)*(abs(b)*10**16//den+101)**2
            a,b=b,(2*j-1)*X*b-(j-1)**2*H*H*a
            den*=H*j
        yield x,10**46//(2*K)
n=51000
def mass(p):
    l=int(n*p)-175
    h=l+350
    assert 0<l<h<n
    ret=[]
    for y in [p-D('.00000121'),p+D('.00000121')]:
        assert 0<y<1
        v=D(comb(n,l))*y**l*(1-y)**(n-l)
        row=[]
        for k in range(l,h+1):
            row.append(max(0,int(v*10**12)-1))
            v=v*(n-k)*y/((k+1)*(1-y))
        ret.append(row)
    return [(l+i,min(a,b)) for i,(a,b) in enumerate(zip(*ret)) if min(a,b)]
R=tab(D('8.75'))
def run():
    # Pack four nonnegative sums at each count pair.
    B=1<<224
    cells=[0]*(1200*3000)
    for t,w in nodes():
        for s in [-1,1]:
            d=D('.0006')+s*D('.00004')+t*D('.00022')
            g=D('.9495')+s*D('.04949')
            x=D('.55')-s*D('.11')+t*D('.05')
            y=D('-.1')+s*D('.035')+t*D('.45')
            X,Y=[int((1+z/g)*10**10) for z in (x,y)]
            assert 0<=X<=2*10**10 and 0<=Y<=2*10**10 and 0<w<=10**14
            pack=w*(1+B*(X+B*(Y+B*(X*X+Y*Y))))
            a,b=[mass(dot(R[i],[d,g,x,y])) for i in (0,2)]
            assert max(i for i,_ in a)<1200 and max(i for i,_ in b)<3000
            for i,u in a:
                ix=i*3000
                r=u*pack
                for j,v in b:
                    cells[ix+j]+=r*v
    total=0
    for c in cells:
        if c:
            c,p=divmod(c,B)
            c,x=divmod(c,B)
            q,y=divmod(c,B)
            total+=q-(x*x+y*y+p-1)//p
    print('surrogate lower millionths',total//10**52)
    assert total>17790*10**52
run()
