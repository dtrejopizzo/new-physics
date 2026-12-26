"""Calibration on a nine-state SIC, from the 039 phase directory."""
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt, factorial, prod, comb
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
mu = list(map(F,t[0].split()[1:]))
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
            loss=(max(r)-min(r))*guard[j]//1000000+Q//40000+375*Q//1000000
            neg[j]+=mult*weight*max(0,loss-x)
    n=[int(F(2,25)*F(KH-KL+2,2*N*Q**3)*v*10**12)+1 for v in neg]
    print("E x 1e12",*n)
    a,b,d,e,c,p,q,r,s=[dot(n,v) for v in zip(*A)]
    L=[0,b,c,d/2,e/2,p/2,q/2,r/2,s/2]
    t=11500000
    check(t>a)
    minors(*[(t-a)*x-y for x,y in zip([1,1,1,0,0,G[0],-G[1],W[0],-W[1]],L)])
    bound=t+2+int(max(n)*F('.0005001'))
    print("E weighted x 1e12",bound)
    check(bound<11600000)
    return n

def qgram(space):
    D=(KH-KL) if space else 2*Q
    N=1536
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
            s=2*y[0]+14*(y[1]+y[2])
            if s:
                for i,u in enumerate(y):
                    for j in range(i+1):
                        mat[i][j]+=10*u*y[j]//(s*H)
    out=[[F(2*Q*mat[max(i,j)][min(i,j)],N*H*D) for i in range(9)] for j in range(9)]
    # Squared-norm margin for midpoint, tails and rounding
    eps=F('.00082') if space else F('.00030')
    width=F('1.208') if space else F(2)
    tails=F('3.4e-6') if space else F('4e-9')
    check(F('16.5')*(4*F('3.142')/(width*N))**2+3*F('1.005')*F('1.4')*tails+F('1e-10')<eps)
    for j in range(9):
        out[j][j]+=eps*(1 if j<3 else 2)*F(100,[4,196,196,28,28,28,28,196,196][j])
    detpos(out)
    return out

def mul(A,B):
    return [[dot(x,y) for y in zip(*B)] for x in A]

from functools import lru_cache
@lru_cache(None)
def energy_shell():
    import subprocess, tempfile
    E=[[F(a,10**6) for a in r] for r in [[1838000, 0, -54898, -58100, -6543, -3218], [0, 1838000, -56105, 52207, -2182, 5772], [-54898, -56105, 1694389, -649, 270, -233], [-58100, 52207, -649, 1693561, -230, -282], [-6543, -2182, 270, -230, 1682181, -74], [-3218, 5772, -233, -282, -74, 1681816]]]
    check(E==list(map(list,zip(*E))))
    for sign,b in ((1,F('1.5')),(-1,F('2.1'))):
        detpos([[sign*(a-b*int(i==j)) for j,a in enumerate(r)] for i,r in enumerate(E)])
    N=1536
    cis=sp['cis']
    rows=[]
    for j in range(N):
        y=KL+(KH-KL)*j//N
        u=y*y//Q
        env=cis(PI*(u-105*Q//100)//(2*Q))[0]
        w=2*y*env**2//Q**2
        L=[a for t in [2*PI*u//Q,-32*y,-32*y-2*PI*u//Q] for a in (2*cis(t)[0],-2*cis(t)[1])]
        rows.append([(a-int(b*Q))*w*(KH-KL)*10**9//(N*Q**3) for a,b in zip(L,mu)])
    rows.extend([[int(a*10**6) for a in r] for r in E])
    data=''.join(' '.join(map(str,r))+'\n' for r in rows)
    print('testing integral rays',flush=True)
    code=Path(__file__).with_name('gridcheck.c').read_bytes()
    check(sha256(code).hexdigest()=="7bbf8a9ea895c4ee84169e10aa35df4302f80538fe0ff6e6530337256d4f394d")
    with tempfile.TemporaryDirectory() as tmp:
        binary=tmp+'/gridcheck'
        subprocess.run(['/usr/bin/cc','-std=c11','-O3','-x','c','-','-o',binary],input=code,check=True)
        subprocess.run([binary],input=data.encode(),check=True)
    return E

@lru_cache(None)
def gram(tag):
    if tag=='E':
        B=energy_shell()
        E=[[(3*x+y+F(i==j,10**6))/4 for j,(x,y) in enumerate(zip(a,b))] for i,(a,b) in enumerate(zip(B,C))]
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

def coefficient(R,U,W,k,offset):
    # [x^(2k−4) y² z²] det(R)/det(R-xX-yU-zW)
    S=3*10**10
    X=[int(x*S) for x in offset]
    check(all(int(x*S)==x*S for x in offset))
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

def pairs(R,Fs,offset,T,k):
    minors(*[x-43 if i<3 else x for i,x in enumerate(R)])
    M=[[F(0)]*(j+1) for j in range(k+1)]
    low=[F(0)]*(k+1)
    for i in range(9):
        for j in range(i+1):
            S=2*prod(gam)*10**34
            B=[[int((a+b)*S/2) for a,b in zip(x,y)] for x,y in zip(T[i],T[j])]
            check(all((a+b)*S==2*c for x,y,z in zip(T[i],T[j],B) for a,b,c in zip(x,y,z)))
            mom=moment(B,k)
            Q=10**80
            for l in range(3,k+1):
                v=coefficient(R,Fs[i],Fs[j],l,offset)
                e=F("5e-9")/43**(2*l)
                h=F(int((v+e)*Q)+1,Q)
                hl=max(0,F(int((v-e)*Q)-1,Q))
                c=1 if i==j else 2
                for r in range(1,l+1):
                    M[l][r]+=h*c*mom[r]/S**r
                low[l]+=hl*c*mom[l]/S**l
    out=[]
    for l in range(3,k+1):
        # powers of -log(1-(exp(t)-1-t))
        t=[F(0),F(0)]+[F(1,factorial(i)) for i in range(2,2*l+1)]
        def times(b,t):
            return [sum((b[i-h]*t[h] for h in range(2,i+1)),F(0)) for i in range(2*l+1)]
        q=[F(0)]*(2*l+1)
        one=[F(1)]+[F(0)]*(2*l)
        b=one
        for j in range(1,l+1):
            b=times(b,t)
            q=[x+y/j for x,y in zip(q,b)]
        b=one
        err=0
        for j in range(1,l):
            b=times(b,q)
            chi=prod(9+2*r for r in range(j,l))
            err+=pmin**min(j-2,0)*b[-1]*chi*M[l][j]/((m*F('.75')**2)**(l-j)*factorial(j))
        scale=F(m,10**12)**l
        out.append((low[l]/scale,M[l][l]/scale,err*(2**l*factorial(l))/scale))
    return out
def coefficients(R,Fs,k,offset):
    from itertools import product as cart
    S=3*10**10
    rows=[[int(x*S) for x in row] for row in [R,offset,*Fs]]
    check(all(a==x*S for arr,row in zip(rows,[R,offset,*Fs]) for a,x in zip(arr,row)))
    values={}
    for a,b,c,e in cart(range(4),repeat=4):
        values[a,b,c,e]=det3([r-a*x-b*y-c*z-e*u for r,x,y,z,u in zip(*rows)])
    basis=[[6,0,0,0],[-11,18,-9,2],[6,-15,12,-3],[-1,3,-3,1]]
    terms=[]
    d=values[0,0,0,0]
    check(d>0)
    for i,j,l,h in cart(range(4),range(3),range(3),range(3)):
        n=i+j+l+h
        if not 1<=n<=3:continue
        v=sum(w*basis[i][a]*basis[j][b]*basis[l][c]*basis[h][e] for (a,b,c,e),w in values.items())
        check(v%1296==0)
        terms.append((i,j,l,h,-v//1296*d**(n-1)))
    table={(0,0,0,0):1}
    for a,b,c,e in cart(range(2*k-5),range(3),range(3),range(3)):
        if a+b+c+e:
            table[a,b,c,e]=sum(v*table[a-i,b-j,c-l,e-h]
                for i,j,l,h,v in terms if i<=a and j<=b and l<=c and h<=e)
    return {s:F(table[2*s-6,2,2,2],d**(2*s))*F(16*factorial(2*s-6),factorial(2*s+2)) for s in range(3,k+1)}

def tilt(n,tail):
    check(max(n)/F(10**6)+tail<30)
    gamma=F(".641") if not tail else F(".52")
    n=[x*gamma for x in n]
    Fs=list(projectors())
    # units micro-TV, R rounded to 5 places
    a=[dot(n,[round(dot(v,r),8) for v in A]) for r in sic()]
    C=[round(dot(a,row)/10**6,5) for row in zip(*Fs)]
    top=50-gamma*tail-F('.075')-F('.01')-F('.00051')*max(n)/10**6
    t=F(int(top*10**5),10**5)
    R=[(t if i<3 else F(0))-x for i,x in enumerate(C)]
    minors(*[x-35 if i<3 else x for i,x in enumerate(R)])
    return R,Fs

def test(tag,k,n,tail):

    H=gram(tag)
    H=[[round(a,10)+F(int(i==j),10**9) for j,a in enumerate(r)] for i,r in enumerate(H)]
    R,Fs=tilt(n,tail)
    if tag=='T':
        global HT,RT
        HT,RT=H,R
        return None
    if tag=='X':
        vals=[488111100, -357054990, 571049680, -336422650, -413342950, 563953010, 592203550, -269785160, -119722610, -357054990, 883221240, -768291010, 563871950, 806325400, -626004210, -502466280, 549189860, -160280570, 571049680, -768291010, 1212502560, -393742180, -771023340, 928249400, 899655250, -294564510, -194231540, -336422650, 563871950, -393742180, 598621090, 635498300, -386136400, -415662520, 536553710, -197915740, -413342950, 806325400, -771023340, 635498300, 868770430, -596953200, -627387490, 535022410, -147282390, 563953010, -626004210, 928249400, -386136400, -596953200, 847432090, 731222030, -351563690, -157347290, 592203550, -502466280, 899655250, -415662520, -627387490, 731222030, 877665090, -270037680, -183674320, -269785160, 549189860, -294564510, 536553710, 535022410, -351563690, -270037680, 561119260, -223918740, -119722610, -160280570, -194231540, -197915740, -147282390, -157347290, -183674320, -223918740, 264097980]
        joint=[[F(x+100*int(i==j),10**10) for j,x in enumerate(vals[9*i:9*i+9])] for i in range(9)]
        check(joint==list(map(list,zip(*joint))))
        low=[F(x,10**5) for x in [4533481, 4643931, 4645296, -17969, -18762, -9485, 42250, 6699, -16915]]
        low=[x+(F("2.274") if i<3 else 0) for i,x in enumerate(low)]
        for r in (RT,R):
            minors(*[x-y for x,y in zip(r,low)])
        minors(*[x-35 if i<3 else x for i,x in enumerate(low)])
        for h in (HT,H):
            detpos([[u-v for u,v in zip(x,y)] for x,y in zip(joint,h)])
        H,R=joint,low
    # Joint nominal error and inverse correction on the same input.
    c=F('.015')
    eps=F('.000738')
    L=[[x-y/3 for x,y in zip(v,P)] for v in Z]
    K=[[dot(x,y)+dot(x[3:],y[3:]) for x in L] for y in L]
    H=[[round((1+c)*(x+eps*eps*y/c),10)+F(i==j,10**9) for j,(x,y) in enumerate(zip(a,b))] for i,(a,b) in enumerate(zip(H,K))]
    detpos(H)
    check(max(H[j][j] for j in range(9))<F('.25'))
    print('TX' if tag=='X' else tag,'R x 1e5',*[int(x*10**5) for x in R])
    T=[]
    for rho in sic():
        p=[round(dot(r,rho),8) for r in A]
        V=covar(p)
        q=[x+F(".00051") for x in p]
        check(min(q)>0)
        L=mul(list(zip(*V)),[[a*b for b in row] for a,row in zip(q,V)])
        T.append([[x*(F(100,gam[len(T)])) for x in r] for r in mul(L,H)])
    I=[1,1,1,0,0,0,0,0,0]
    check(det3(R)>0)
    minors(*[50*x-y for x,y in zip(I,R)])
    def tr_inv(v):
        return (det3([x+y for x,y in zip(R,v)])-det3([x-y for x,y in zip(R,v)])-2*det3(v))/(2*det3(R))
    def rnd(x):
        return round(x,10)
    a=shift
    u=F(".94939")
    check(u*u>=1-8*a/3)
    K=sum(tr_inv(v)**2 for v in Fs)+F("1e-10")
    z0=a*tr_inv(I)/(3*u)
    z=z0+max(0,a*a*K-z0*z0)*50/(2*u)
    check(u+50*z+F('2e-9')<1)
    d=F('2e-9')
    loss=((u+d)**2-(1-8*a/3))+100*((u+d)*z-u*z0)
    loss+=2500*(max(0,z*z-a*a*(K-F('2e-10')))+(8*a/3)*(F(1,43)-F(1,50))**2/4)
    check(loss <= (1-pmin)*u*u)
    offset=[rnd(u*x+z*y)+(F("1e-9") if x else 0) for x,y in zip(I,R)]
    Fs=[[rnd(x-a*tr_inv(v)*y) for x,y in zip(v,R)] for v in Fs]
    return costs(R,Fs,offset,T,k),pairs(R,Fs,offset,T,k)
def costs(R,Fs,offset,T,k):
    minors(*[x-43 if i<3 else x for i,x in enumerate(R)])
    M=[[F(0)]*(j+1) for j in range(k+1)]
    low=[F(0)]*(k+1)
    from itertools import combinations_with_replacement
    for idx in combinations_with_replacement(range(9),3):
        S=3*prod(gam)*10**34
        D=[[sum(t)*S/3 for t in zip(*rs)] for rs in zip(*(T[i] for i in idx))]
        check(all(t.denominator==1 for row in D for t in row))
        B=[[int(t) for t in row] for row in D]
        mom=moment(B,k)
        Q=10**80
        vs=coefficients(R,[Fs[i] for i in idx],k,offset)
        c=[0,1,3,6][len(set(idx))]
        for l in range(3,k+1):
            v=vs[l]
            e=F("5e-9")/43**(2*l)
            h=F(int((v+e)*Q)+1,Q)
            hl=max(0,F(int((v-e)*Q)-1,Q))
            for r in range(1,l+1):
                M[l][r]+=h*c*mom[r]/S**r
            low[l]+=hl*c*mom[l]/S**l
    out=[]
    for l in range(3,k+1):
        # powers of -log(1-(exp(t)-1-t))
        t=[F(0),F(0)]+[F(1,factorial(i)) for i in range(2,2*l+1)]
        def times(b,t):
            return [sum((b[i-h]*t[h] for h in range(2,i+1)),F(0)) for i in range(2*l+1)]
        q=[F(0)]*(2*l+1)
        one=[F(1)]+[F(0)]*(2*l)
        b=one
        for j in range(1,l+1):
            b=times(b,t)
            q=[x+y/j for x,y in zip(q,b)]
        b=one
        err=0
        for j in range(1,l):
            b=times(b,q)
            chi=prod(9+2*r for r in range(j,l))
            err+=pmin**min(j-3,0)*b[-1]*chi*M[l][j]/((m*F('.75')**2)**(l-j)*factorial(j))
        scale=F(m,10**12)**l
        out.append((low[l]/scale,M[l][l]/scale,err*(2**l*factorial(l))/scale))
    return out
pmin=F('.998')
shift=F('.037')
def J(k,b):
    a=1-shift*(1+2*b)
    f=sum(2*comb(2*k,j)*a**(2*k-j)*(b-1)**j/(j+2) for j in range(2*k+1))
    slope=sum(4*k*comb(2*k-1,j)*a**(2*k-1-j)*(b-1)**j*(F(1,j+3)-2*shift/F(j+2)) for j in range(2*k))
    return f,slope

k=14
def ceiling(tag,data,divisor):
    if tag=='E':
        s=1
        v=[-5494,287850,-3155992,10051946,-7788229,1000000]
    else:
        s=0
        v=[-702,58189,-836934,3320768,-3469688,1000000]
    a=[F(0)]*(k+1)
    for j,x in enumerate(v):
        for h,y in enumerate(v):
            r=3+s+j+h
            a[r]+=F(x*y,r*(r-1)*(r-2))
    def tangent(b):
        f,g=zip(*(J(j,b) for j in range(3,k+1)))
        return dot(a[3:],f),dot(a[3:],g)
    left,right=F(-1),F(1)
    for _ in range(22):
        b=(left+right)/2
        t,u=tangent(b)
        if u<0:left=b
        else:right=b
    haar=min(t+u*(x-b) for x in (-1,1))
    check(haar>0)
    top=sum(z*(hi if z>0 else lo) for z,(lo,hi,e) in zip(a[3:],data))
    remainder=sum(abs(z)*e for z,(lo,hi,e) in zip(a[3:],data))
    print(tag,'tangent',b,'Haar lower',int(haar),'Gaussian, remainder x 1e9',*[int(x/haar*10**9)+1 for x in (top/divisor,remainder)])
    return (top/divisor+remainder)/haar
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

@lru_cache(None)
def inverse_exp(e):
    # Upper to 10^-15 via 101 Taylor terms, e in hundredths.
    e=min(5000,e)
    return int(10**15/exp_lower(F(e,100)))+1

def subsets():
    p=[[round(dot(v,r),8) for v in A] for r in sic()]
    for h in range(1,256):
        v=[sum(y for i,y in enumerate(r) if h>>i&1) for r in p]
        yield [min(F('.25'),x*(1-x)+F('.00051'))*(F(100,gam[i])) for i,x in enumerate(v)]

gam=[110,112,114,77,78,75,116,111,107]
check(sum(gam)==900 and min(gam)>=75)
variances=list(subsets())
def dual_failure(z,u,limit):
    c=[v*v for v in expansion(z)]
    check(sum(c)<162 and max(c)<64 and sum(x*100/g for x,g in zip(c,gam))<200)
    B=[[0]*9 for _ in range(9)]
    total=0
    for h,var in enumerate(variances,1):
        v=dot(c,var)+4*limit
        check(m*u*u>v>0)
        loss=inverse_exp(int(50*m*u*u/v))
        if v>=10 and m*u*u>=16*v:
            loss=(loss+4)//5
        baseline=inverse_exp(int(50*m*limit*limit/v))
        if v>=10 and m*u*u>=12*v and 5000*u<=v:
            factor=isqrt(int(10**10*m*u*u/v))
            loss=1+46000*inverse_exp(int(50*m*u*u/v))//factor
            baseline=inverse_exp(int(50*m*u*(2*limit-u)/v))
        total+=2*baseline
        for a in range(9):
            for b in range(a):
                if (h>>a ^ h>>b)&1:
                    B[a][b]+=loss
    return F(total+max(map(max,B)),10**15)

for m in (316000000,315200000):
    eta=F('.00972')
    d=F('.000219')
    up=[8024,8702,8776,8098,8254,8258,8701,8875,1852]
    etas=[9050,9720,9720,9400,9400,9400,9720,9720,9000]
    guard=[]
    p2=0
    for z,v,ee in zip(Z,up,etas):
        for y in Z:
            minors(*[F('12.753')*x+a-b for x,a,b in zip(P,z,y)])
        minors(*[F(v,1000)*x-a for x,a in zip(P,z)])
        tr=max(2*(F(v,1000)+F('.000001'))-1,F('14.400002'))
        limit=F(ee,10**6)
        check(limit<=eta)
        guard.append(int(10**6*limit/(1-2*eta))+1)
        u=limit-tr*F('.0005')-24*F('1.1e-9')
        check(u>0)
        p2+=dual_failure(z,u,limit)
    
    check(3*F('12.754')*eta/(1-2*eta)+F('.000001')+F('1.407')*F('.00003')/F('.08')<F('.38'))
    check((F('.624')*(d+F('.000501'))*F('1.005'))**2*F(8,3)<F('.000738')**2)
    for charge,coef,scale in [('11.6','.641',4),('5','.52',1)]:
        p,r=F(charge),F(coef)
        check((2*r-1)*49>(r*r+(F("1.015")*scale-1)/4)*p)
    check(F('.08')*(3*F('6.7')-F('11.12'))*(1+F('2e-11'))<F('.72'))
    lam=F('.65')
    check(290**2*prod(1-lam*100/g for g in gam)>1)
    p1=255*290/exp_lower(2*m*lam*d*d)
    print("launches",9*m,"frequency failure upper x 1e9",*[1+int(x*10**9) for x in (p1,p2)])
    check(m%100==0)
    # Both exterior tails from the signed vertical contours.
    check(F('8.083')*(1+F(45)/F('213.5')**2)<F('8.1'))
    check(F('.72')*F('8.1')**2*(F('213.5')**(-3)+F('245.5')**(-3))/
          (F('.995')*6*F('3.14159'))<F('.43e-6'))
    n=energy()
    probs=[p1,p2]
    control=probs[:]
    for tag,v,tail in [('E',n,0),('T',[44385,8343,879363,253475,428621,43629,23686753,4196239,1],F('.01')),('X',[8557864,1,1,11043409,1,1,1,5882197,1],F('.43'))]:
        loss=test(tag,k,v,tail)
        if loss is not None:
            probs.append(ceiling(tag,loss[0],pmin))
            control.append(ceiling(tag,loss[1],1))
    check(len(probs)==4)
    print("failure upper x 1e9",*[1+int(x*10**9) for x in probs])
    
    print("sum upper x 1e9",sum(1+int(x*10**9) for x in probs))
    print("paired control upper x 1e9",*[1+int(x*10**9) for x in control])
    if m==316000000:
        check(sum(probs)<F(".05")<sum(control))
    else:
        mix=probs[:3]+control[3:]
        print("mixed upper x 1e9",sum(1+int(x*10**9) for x in mix))
        check(sum(mix)<F(".05")<min(sum(probs),sum(control)))
    print("PASS")
