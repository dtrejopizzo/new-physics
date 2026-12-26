"""Calibration on a nine-state SIC, from the 039 phase directory."""
from fractions import Fraction as F
from hashlib import sha256
from math import factorial, prod, comb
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
    N=32768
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


        env=cis(PI*(u-105*Q//100)//(2*Q))[0]
        weight=2*y*env**2//Q**2+Q//1000
        mult=1 if i==0 or i==N else 2
        for j,x in enumerate(r):
            loss=(max(r)-min(r))*guard[j]//1000000+Q//40000
            neg[j]+=mult*weight*max(0,loss-x)
    n=[int(F(2,25)*F(KH-KL+2,2*N*Q**3)*v*10**12)+1 for v in neg]
    print("E x 1e12",*n)
    a,b,d,e,c,p,q,r,s=[dot(n,v) for v in zip(*A)]
    L=[0,b,c,d/2,e/2,p/2,q/2,r/2,s/2]
    t=10600000
    check(t>a)
    minors(*[(t-a)*x-y for x,y in zip([1,1,1,0,0,G[0],-G[1],W[0],-W[1]],L)])
    bound=t+2+int(max(n)*F('.0005001'))
    print("E weighted x 1e12",bound)
    check(max(n)<31000000)
    return n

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
            s=4*y[0]+13*(y[1]+y[2])
            if s:
                for i,u in enumerate(y):
                    for j in range(i+1):
                        mat[i][j]+=10*u*y[j]//(s*H)
    out=[[F(2*Q*mat[max(i,j)][min(i,j)],N*H*D) for i in range(9)] for j in range(9)]
    # Squared-norm margin for midpoint, tails and rounding
    eps=F('.0072') if space else F('.0026')
    width=F('1.208') if space else F(2)
    tails=F('3.4e-6') if space else F('4e-9')
    check(F('16.5')*(4*F('3.142')/(width*N))**2+3*F('1.005')*F('1.3')*tails+F('1e-10')<eps)
    for j in range(9):
        out[j][j]+=eps*(1 if j<3 else 2)*F(100,[16,169,169,52,52,52,52,169,169][j])
    detpos(out)
    return out

def mul(A,B):
    return [[dot(x,y) for y in zip(*B)] for x in A]

def gram(tag):
    if tag=='E':
        E=[[u+F(int(i==j),10**6) for j,u in enumerate(r)] for i,r in enumerate(C)]
        Y=[z[3:] for z in Z]
        return [[F('.04')**2*x for x in row] for row in mul(mul(Y,E),list(zip(*Y)))]
    B=[[x-y/3 for x,y in zip(z,P)] for z in Z]
    kernel=mul(mul(B,qgram(tag=='X')),list(zip(*B)))
    return [[F('.04')**2*3*F('1.005')*x for x in row] for row in kernel]

def covar(mid):
    return [[(int(i==j)-a) for i,a in enumerate(mid)] for j in range(9)]

def moment(M,k):
    # Gaussian quadratic norms via det(I-2tM)^(-1/2).
    traces=[0]
    A=M
    for r in range(1,k+1):
        traces.append(sum(row[i] for i,row in enumerate(A)))
        if r<k:
            A=mul(A,M)
    s=[F(1)]
    for r in range(1,k+1):
        s.append(sum(s[r-j]*2**(j-1)*traces[j] for j in range(1,r+1))/r)
    return [factorial(j)*v for j,v in enumerate(s)]

def projectors():
    # (4P-I)/3 in orthonormal SIC basis, scaled by S.
    S=10**10
    for l in range(3):
        for a,b in [(S,0),(-S//2,8660254038),(-S//2,-8660254038)]:
            y=[S,S,S,0,0,0,0,0,0]
            y[(l+2)%3]=-S
            j=[3,7,5][l]
            y[j]=-2*a
            y[j+1]=-2*b if l!=2 else 2*b
            yield [F(x,3*S) for x in y]

def det3(y):
    a,b,c,d,e,p,q,r,s=y
    return a*b*c-a*(r*r+s*s)-b*(p*p+q*q)-c*(d*d+e*e)+2*((d*r-e*s)*p+(d*s+e*r)*q)

def coefficient(R,U,W,k):
    # [x^(2k−4) y² z²] det(R)/det(R-xI-yU-zW)
    S=3*10**10
    X=[S,S,S,0,0,0,0,0,0]
    Y=[int(t*S) for t in U]
    Z=[int(t*S) for t in W]
    A=[int(t*S) for t in R]
    for row,src in ((A,R),(Y,U),(Z,W)):
        check(all(a==t*S for a,t in zip(row,src)))
    values={}
    for a in range(4):
        for b in range(4):
            for c in range(4):
                values[a,b,c]=det3([r-a*x-b*y-c*z for r,x,y,z in zip(A,X,Y,Z)])
    basis=[[6,0,0,0],[-11,18,-9,2],[6,-15,12,-3],[-1,3,-3,1]]
    terms=[]
    for i in range(4):
        for j in range(3):
            for l in range(3):
                if not 1<=i+j+l<=3:continue
                v=sum(w*basis[i][a]*basis[j][b]*basis[l][c] for (a,b,c),w in values.items())
                check(v%216==0)
                terms.append((i,j,l,-v//216))
    d=values[0,0,0]
    table={(0,0,0):1}
    for a in range(2*k-3):
        for b in range(3):
            for c in range(3):
                if a+b+c:
                    table[a,b,c]=sum(v*table[a-i,b-j,c-l]*d**(i+j+l-1)
                        for i,j,l,v in terms if i<=a and j<=b and l<=c)
    return F(table[2*k-4,2,2],d**(2*k))*F(8*factorial(2*k-4),factorial(2*k+2))

def tilt(n,tail):
    Fs=list(projectors())
    # units micro-TV, R rounded to 5 places
    a=[dot(n,[round(dot(v,r),8) for v in A]) for r in sic()]
    C=[round(dot(a,row)/10**6,5) for row in zip(*Fs)]
    top=50-tail-2*d*eta*F('.624')*10**6-F('.01')-F('.00051')*max(n)/10**6
    t=F(int(top*10**5),10**5)
    R=[(t if i<3 else F(0))-x for i,x in enumerate(C)]
    minors(*[x-35 if i<3 else x for i,x in enumerate(R)])
    return R,Fs

def test(tag,k,n,tail):
    H=gram(tag)
    H=[[round(a,10)+F(int(i==j),10**9) for j,a in enumerate(r)] for i,r in enumerate(H)]
    detpos(H)
    check(max(H[j][j] for j in range(9))<F('.25'))
    R,Fs=tilt(n,tail)
    print(tag,'R x 1e5',*[int(x*10**5) for x in R])
    T=[]
    for rho in sic():
        p=[round(dot(r,rho),8) for r in A]
        V=covar(p)
        q=[x+F(".00051") for x in p]
        check(min(q)>0)
        L=mul(list(zip(*V)),[[a*b for b in row] for a,row in zip(q,V)])
        T.append([[x*(F(5,4) if 3<=len(T)<6 else F(10,11)) for x in r] for r in mul(L,H)])
    M=[0]*(k+1)
    for i in range(9):
        for j in range(i+1):
            S=88*10**34
            B=[[int((a+b)*S/2) for a,b in zip(x,y)] for x,y in zip(T[i],T[j])]
            check(all((a+b)*S==2*c for x,y,z in zip(T[i],T[j],B) for a,b,c in zip(x,y,z)))
            mom=moment(B,k)
            Q=10**52
            v=coefficient(R,Fs[i],Fs[j],k)+F("1e-9")/35**(2*k)
            h=F(int(v*Q)+1,Q)
            for r in range(k+1): M[r]+=h*(1 if j==i else 2)*mom[r]/S**r
    b=[F(1)]+[F(0)]*(2*k)
    S=0
    for j in range(1,k+1):
        b=[sum((b[i-h]/factorial(h) for h in range(2,i+1)),F(0)) for i in range(2*k+1)]
        chi=prod(9+2*l for l in range(j,k))
        S+=b[-1]*chi*M[j]/((m*F(16,25))**(k-j)*factorial(j))
    return S*(2**k*factorial(k))/(haar*(F(m,10**12))**k)
# Lower bound for the uniform pure-state integral at the worst direction.
k=10
b=F('-.723')
value=sum(2*comb(2*k,j)*(b-1)**j/(j+2) for j in range(2*k+1))
slope=sum(2*j*comb(2*k,j)*(b-1)**(j-1)/(j+2) for j in range(1,2*k+1))
haar=F('.0015')
check(min(value+slope*(x-b) for x in (-1,1))>haar)

def expansion(z):
    # FCL1 coefficient magnitude ceilings on one dual in the physical basis.
    O=(0,0)
    T=[[(1,0),O,G],[O,(1,0),W],[O,O,(1/F('1.000007761988'),0)]]
    out=[]
    for i in range(3):
        for v in [(1,0),(-F(1,2),F('.8660254038')),(-F(1,2),-F('.8660254038'))]:
            r=[tuple(a-b for a,b in zip(x,product(v,y))) for x,y in zip(T[i],T[(i+1)%3])]
            h=[norm(x) for x in r]
            for j,k in ((0,1),(0,2),(1,2)):
                a,b=product(conj(r[j]),r[k])
                h.extend((2*a,-2*b))
            out.append(abs(round((2*dot(z,h)-1)/3,6))+F('1e-6'))
    check(max(out)<12)
    return out

from functools import lru_cache
@lru_cache(None)
def inverse_exp(e):
    # Round the exponential reciprocal upward, e in hundredths.
    e=min(5000,e)
    return int(10**15/exp_lower(F(e,100)))+1

def subsets():
    p=[[round(dot(v,r),8) for v in A] for r in sic()]
    for h in range(1,256):
        v=[sum(y for i,y in enumerate(r) if h>>i&1) for r in p]
        yield [min(F('.25'),x*(1-x)+F('.00051'))*(F('1.25') if 3<=i<6 else F(10,11)) for i,x in enumerate(v)]

variances=list(subsets())
def dual_failure(z,u,limit):
    c=[v*v for v in expansion(z)]
    B=[[0]*9 for _ in range(9)]
    total=0
    for h,var in enumerate(variances,1):
        v=dot(c,var)+5*limit
        check(m*u*u>v>0)
        loss=inverse_exp(int(50*m*u*u/v))
        baseline=inverse_exp(int(50*m*limit*limit/v))
        total+=2*baseline
        for a in range(9):
            for b in range(a):
                if (h>>a ^ h>>b)&1:
                    B[a][b]+=loss
    return F(total+max(map(max,B)),10**15)

m=440000000
eta=F('.00967')
d=F('.00017')
up=[8024,8702,8776,8098,8254,8258,8701,8875,1852]
etas=[9050,9670,9670,9400,9400,9400,9650,9670,9000]
guard=[]
p2=0
for z,v,ee in zip(Z,up,etas):
    for y in Z:
        minors(*[F('12.82')*x+a-b for x,a,b in zip(P,z,y)])
    minors(*[F(v,1000)*x-a for x,a in zip(P,z)])
    tr=max(2*(F(v,1000)+F('.01'))-1,F('14.42'))
    limit=F(ee,10**6)
    check(limit<=eta)
    guard.append(int(10**6*limit/(1-2*eta))+1)
    u=limit-tr*F('.0005')-24*F('1.1e-9')
    check(u>0)
    p2+=dual_failure(z,u,limit)
check(3*F('12.83')*eta/(1-2*eta)+F('.000001')<F('.38'))
check(F('.08')*(3*F('6.7')-F('11.12'))*(1+F('2e-11'))<F('.72'))
lam=F('.72')
# (1-.72/.8)^(-3/2) < 32
p1=255*32*(1-lam*F(10,11))**(-3)/exp_lower(2*m*lam*d*d)
print("launches",9*m,"frequency failure upper x 1e9",*[1+int(x*10**9) for x in (p1,p2)])
check(m%10==0)
print("per probe launches",11*m//10,8*m//10,11*m//10)
# Both exterior tails from the signed vertical contours.
check(F('8.083')*(1+F(45)/F('213.5')**2)<F('8.1'))
check(F('.72')*F('8.1')**2*(F('213.5')**(-3)+F('245.5')**(-3))/
      (F('.995')*6*F('3.14159'))<F('.43e-6'))
n=energy()
probs=[p1,p2]
for tag,v,tail in [('E',n,0),('T',[44385,8343,879363,253475,428621,43629,23686753,4196239,1],F('.01')),('X',[8557864,1,1,11043409,1,1,1,5882197,1],F('.43'))]:
    probs.append(test(tag,k,v,tail))
print("failure upper x 1e9",*[1+int(x*10**9) for x in probs])
check(sum(probs)<F('.05'))
print('PASS')
