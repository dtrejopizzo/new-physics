"""Calibration on a nine-state SIC, from the 039 phase directory."""
from fractions import Fraction as F
from hashlib import sha256
from math import factorial
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("calibration ceiling")


def receipt(name, digest):
    base = Path(__file__).resolve().parent
    path = base / Path(name).name
    if not path.is_file():
        path = base.parent.parent / name
    r = path.read_bytes()
    check(sha256(r).hexdigest() == digest)
    return r.decode().splitlines()


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def inverse(A):
    n = len(A)
    W = [r+[int(j==k) for k in range(n)] for j,r in enumerate(A)]
    for j in range(n):
        k = max(range(j,n), key=lambda i: abs(W[i][j]))
        W[k],W[j] = W[j],W[k]
        W[j] = [x/W[j][j] for x in W[j]]
        for i in range(n):
            if i != j:
                W[i] = [x-W[i][j]*y for x,y in zip(W[i],W[j])]
    cols = list(zip(*(r[n:] for r in W)))
    for j,u in enumerate(cols):
        check(all(dot(a,u)==int(i==j) for i,a in enumerate(A)))
    return cols


def detpos(M):
    # Sylvester via successive real positive pivots.
    d = F(1)
    while M:
        v = M[0][0]
        check(v > 0)
        d *= v
        M = [[a-b*r[0]/v for a,b in zip(r[1:],M[0][1:])] for r in M[1:]]
    return d


def product(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c


def conj(z):
    return z[0],-z[1]


def norm(z):
    return dot(z,z)


def sic():
    # Real rational substitutes. Retain common 1/sqrt(2) until squaring.
    h = F("1.000007761988")
    b = F(".866025403784")
    check(abs(h*h*(1-g-w)-1)<F("1e-11"))
    check(abs(b*b-F(3,4))<F("1e-11"))
    for j in range(3):
        for t in [(1,0),(-F(1,2),b),(-F(1,2),-b)]:
            v = [(0,0)]*3
            v[j] = (1,0)
            v[(j+1)%3] = (-t[0],-t[1])
            a,c,u = v
            u = (h*u[0],h*u[1])
            a = tuple(x-y for x,y in zip(a,product(G,u)))
            c = tuple(x-y for x,y in zip(c,product(W,u)))
            r = [norm(c),*product(c,conj(a)),norm(u),
                 *product(u,conj(a)),*product(u,conj(c))]
            yield [1]+[F(x,2) for x in r]


def dual(u):
    a,b,d,e,c,p,q,r,s = u
    check(a == 1)
    y = [a-b-c-2*(G[0]*p-G[1]*q+W[0]*r-W[1]*s),b,c,d,e,p,q,r,s]
    # Printed-coefficient test 8.92 P - B > 0, P inverse printed Gram.
    P = [1-w,1-g,1,*product(W,conj(G)),-G[0],G[1],-W[0],W[1]]
    a,b,c,d,e,p,q,r,s = [F("8.92")*x/(1-g-w)-z for x,z in zip(P,y)]
    x,z,t = (d,e),(p,q),(r,s)
    check(a>0 and a*b>norm(x))
    check(a*b*c+2*dot(product(x,t),z)>a*norm(t)+b*norm(z)+c*norm(x))
    check(dot(y[:3],y[:3])+2*dot(y[3:],y[3:])<119)
    return y


def exp_lower(x):
    check(x>=0)
    return sum(x**k/factorial(k) for k in range(101))


t = receipt("phase-032-three-packets/experiments/marginals.txt",
            "d6416d5ebd2155b52a4cac260e6858ec9cd55b5f65d5924882db1dfe9c63bfe5")
C = [list(map(F,r.split()[1:])) for r in t if r.startswith("cov ")]
check(len(C)==6 and max(sum(map(abs,r)) for r in C)+F("2e-7")<F("2.15"))
t = receipt("phase-038-common-accuracy/experiments/common.txt",
            "3fd3115fd1ab1558ed09a32d07a47f982189efdcf8f6e3bd99ae801c51451223")
A = [[F(int(x),10**12) for x in r.split()] for r in t[4:13]]
G = (F("-.003502086563"),F(".001535671497"))
W = (F("-.000762402883"),F(".000565366573"))
g,w = norm(G),norm(W)
Z = [dual(u) for u in inverse(A)]
factor = F(".04")**2*F("2.15")
check(max(factor*dot(a,a) for a in Z)<F(".25"))
check(F("1.005")**2*F("119.000001")*4/3<161)

base=Path(__file__).resolve().parent
path=base/"spectra.py"
if not path.is_file():
    path=base.parent.parent/"phase-035-alphabet"/"checks"/"spectra.py"
check(sha256(path.read_bytes()).hexdigest()=='c1c4927f3943fab8715fc0ac09d34f55b1351b0a7a0c16b48d26a0ecafb46981')
sp=run_path(str(path))
Q,PI,KL,KH=(sp[k] for k in ('Q','PI','KL','KH'))
P=[x/(1-g-w) for x in [1-w,1-g,1,*product(W,conj(G)),-G[0],G[1],-W[0],W[1]]]
def minors(a,b,c,d,e,p,q,r,s):
    x,z,t=(d,e),(p,q),(r,s)
    check(a>0 and a*b>norm(x))
    check(a*b*c+2*dot(product(x,t),z)>a*norm(t)+b*norm(z)+c*norm(x))

def energy():
    N=16384
    H=[[int(Q*(x+F(23,6)*y)) for x,y in zip(z,P)] for z in Z]
    for h in H:
        check(dot(h[:3],h[:3])+2*dot(h[3:],h[3:])<(20*Q)**2)
    cis=sp['cis']
    neg=[0]*9
    for i in range(N+1):
        y=KL+(KH-KL)*i//N
        u=y*y//Q
        a,b=cis(2*PI*u//Q)
        c,d=cis(-32*y)
        row=[Q,Q,Q,2*a,-2*b,2*c,-2*d,2*(a*c+b*d)//Q,2*(b*c-a*d)//Q]
        r=[dot(row,h)//Q for h in H]
        # 0.0096*(max-min) with a full margin for interpolation and transfer.
        loss=(max(r)-min(r))*96//10000+Q//10000
        env=cis(PI*(u-105*Q//100)//(2*Q))[0]
        weight=2*y*env**2//Q**2+Q//250
        mult=1 if i==0 or i==N else 2
        for j,x in enumerate(r):
            neg[j]+=mult*weight*max(0,loss-x)
    n=[int(F(2,25)*F(KH-KL+2,2*N*Q**3)*v*10**12)+1 for v in neg]
    print("E x 1e12",*n)
    a,b,d,e,c,p,q,r,s=[dot(n,v) for v in zip(*A)]
    L=[0,b,c,d/2,e/2,p/2,q/2,r/2,s/2]
    t=10460000
    check(t>a)
    minors(*[(t-a)*x-y for x,y in zip([1,1,1,0,0,G[0],-G[1],W[0],-W[1]],L)])
    bound=t+2+int(max(n)*F('.0005001'))
    print("E weighted x 1e12",bound)
    check(bound<10480000)

def qgram(space):
    D=(KH-KL) if space else 2*Q
    N=512
    H=10**21
    mat=[[0]*9 for i in range(9)]
    for waves in sp['fourier'](space).values():
        cols=[[v*H//Q for pair in reversed(w) for v in pair] for w in waves]
        coeffs=[z[i::2] for z in cols for i in range(2)]
        for t in range(1-N,N,2):
            x=[]
            for col in coeffs:
                v=0
                for r in col:
                    v=r+(v*t//N)
                x.append(v)
            a,b,c,d,e,f=x
            y=[a*a+b*b,c*c+d*d,e*e+f*f,2*(a*c+b*d),2*(b*c-a*d),
               2*(a*e+b*f),2*(b*e-a*f),2*(c*e+d*f),2*(d*e-c*f)]
            s=sum(y[:3])
            if s:
                for i,u in enumerate(y):
                    for j in range(i+1):
                        mat[i][j]+=u*y[j]//(s*H)
    out=[[F(2*Q*mat[max(i,j)][min(i,j)],N*H*D) for i in range(9)] for j in range(9)]
    # Squared-norm margin for midpoint, tails and rounding
    eps=F('.0072') if space else F('.0026')
    width=F('1.208') if space else F(2)
    tails=F('3.4e-6') if space else F('4e-9')
    check(F('16.5')*(4*F('3.142')/(width*N))**2+3*F('1.005')*tails+F('1e-10')<eps)
    for j in range(9):
        out[j][j]+=eps*(1 if j<3 else 2)
    detpos(out)
    return out

def mul(A,B):
    return [[dot(x,y) for y in zip(*B)] for x in A]

def gram(tag):
    if tag=='E':
        return [[factor*dot(x[3:],y[3:]) for y in Z] for x in Z]
    B=[[x-y/3 for x,y in zip(z,P)] for z in Z]
    kernel=mul(mul(B,qgram(tag=='X')),list(zip(*B)))
    return [[F('.04')**2*3*F('1.005')*x for x in row] for row in kernel]

def covar(mid):
    return [[(int(i==j)-a) for i,a in enumerate(mid)] for j in range(9)]

def test(tag,k,limit):
    H=gram(tag)
    # Loewner upper via integer rounding
    H=[[round(a,10)+F(int(i==j),10**9) for j,a in enumerate(r)] for i,r in enumerate(H)]
    detpos(H)
    check(max(H[j][j] for j in range(9))<F('.25'))
    prod=F(1)
    for rho in sic():
        p=[round(dot(r,rho),8) for r in A]
        check(min(p)>0)
        V=covar(p)
        L=mul(mul(V,H),list(zip(*V)))
        q=[x+F(".00051") for x in p]
        M=[[F(int(i==j),1)/q[i]-k*a for j,a in enumerate(row)] for i,row in enumerate(L)]
        prod*=detpos(M)
        for x in q:
            prod*=x
    print(tag,'det product x 1e18 floor',int(prod*10**18))
    check(prod*limit**2>1)

energy()
m=1100000000
d,u=F('.000105'),F('.00097')
eta=F('16.86')*F('.0005')+24*F('1.1e-9')+u
check(eta/(1-2*eta)<F('.0096'))
check(3*F('13.21')*eta/(1-2*eta)+F('1e-6')<F('.38'))
print("launches",9*m,"eta x 1e10",int(eta*10**10))
x=4*m*d*d
check(x>9 and x/9<F("2.33")**2)
p1=255*(x/9)**4*F("2.33")/exp_lower((x-9)/2)
p2=4590/exp_lower(2*m*u*u/161)
probs=[p1,p2]
for tag,a,limit,budget,rad in [
        ('E',17,15910,10480000,'38.2e-6'),
        ('T',13,228,4330310,'44.3e-6'),
        ('X',13,248,10663247,'38e-6')]:
    radius=F(rad)
    k=a+F('0.1')
    test(tag,k,limit)
    check(30**2*a<F(".004")**2*m)
    check(a/(1-F('.004'))<k)
    check((81+a*m*radius**2)/900<F('.15'))
    probs.append(limit/(F('.85')*exp_lower(a*m*radius**2/2)))
    risk=F(budget,10**12)+radius+2*d*eta*F('.624')+F('1e-11')
    check(risk<F('.00005'))
    print(tag,"upper x 1e12",int(risk*10**12)+1)
print("failure upper x 1e9",*[int(p*10**9)+1 for p in probs])
check(sum(probs)<F('.05'))
print("PASS")
