from fractions import Fraction as F
from itertools import product
from math import prod,isqrt
def experiment(e,alt,d):
    tab={}
    for j in (1,2):
        for s,L in ((0,F(1,100)),(j,F(99,100))):
            for a,b in product(range(2),repeat=2):
                W=L*F(1 if a==b else 19,40)
                p=[e*(s==1)/2,e*(a+(s==2 and alt==b))/2,e*b/2]
                for bits in product(range(2),repeat=3):
                    row=tab.setdefault(bits[:d],[0,0])
                    row[j-1]+=W*prod(t if bit else 1-t for t,bit in zip(p,bits))
    assert all(sum(v[i] for v in tab.values())==1 for i in (0,1))
    return {k:((a+b)/2,(a-b)/2) for k,(a,b) in tab.items()}
from itertools import permutations
from math import factorial,comb
D=10**110
N=99600
p=1200
order=34
grid=[(i,j) for i in range(order+1) for j in range(order+1-i)]
corners=list(product((F(1,2),F(1)),(F(9,80),F(9,40))))
def root(x):
    return F(isqrt(x.numerator*D**2//x.denominator),D)
def blocks(e,y,g,b):
    L=F(99,100)
    a,c=root(1-y),root(y)
    t=experiment(e,0,3);u=experiment(e,1,3)
    keys=['000','100','010','001','110','101','011','111']
    A=[[[F(0)]*8 for _ in keys] for _ in range(4)]
    for i,key in enumerate(keys):
        k=tuple(map(int,key))
        for h,j in enumerate((0,3)):
            A[j][i][i]=(1-y)*t[k][h]+y*u[k][h]
    for i,j,f,h in [(2,3,e*g*b*(1-L/2-e*L/4),e*g*b*(L/2-e*L/4)),(4,5,e*e*L*g*b/4,e*e*L*g*b/4)]:
        for l,r in [(0,f),(3,h)]:
            A[l][i][j]=A[l][j][i]=r
    for i,j,r in [(1,2,e*g*L/8*(a+(1-e/2)*c)),(1,3,e*e*L*b*c/4),(4,6,e*e*L*b*c/4),(5,6,e*e*L*g*c/16)]:
        A[1][i][j]=A[1][j][i]=A[2][i][j]=r
        A[2][j][i]=-r
    return A
pairs=[(i,j) for block in [[0],[1,2,3],[4,5,6],[7]] for i in block for j in block]
def solve(A):
    r=A[0]
    m=[[(r[i][k] if l==j else F(0))+(r[l][j] if k==i else F(0)) for k,l in pairs]+[2*a[i][j] for a in A[1:]] for i,j in pairs]
    for i in range(20):
        assert m[i][i]>0
        m[i]=[v/m[i][i] for v in m[i]]
        for j in range(20):
            if i!=j and m[j][i]:
                m[j]=[v-m[j][i]*w for v,w in zip(m[j],m[i])]
    return [[int(row[k]*D) for row in m] for k in range(20,23)]
def exactsolve(A):
    r=A[0]
    m=[[(r[i][k] if l==j else F(0))+(r[l][j] if k==i else F(0)) for k,l in pairs]+[2*a[i][j] for a in A[1:]] for i,j in pairs]
    for i in range(20):
        assert m[i][i]>0
        m[i]=[v/m[i][i] for v in m[i]]
        for j in range(20):
            if i!=j and m[j][i]:
                m[j]=[v-m[j][i]*w for v,w in zip(m[j],m[i])]
    return [[row[k] for row in m] for k in range(20,23)]
terms=[[(pairs.index((i,k)),pairs.index((k,j))) for k in range(8) if (i,k) in pairs] for i,j in pairs]
def mul(A,B):
    return [sum(A[i]*B[j] for i,j in t)//D for t in terms]
def chain(A,H,n):
    yield A
    for k in range(1,n+1):
        A=[(v-w)//(scale*k) for v,w in zip(mul(H,A),mul(A,H))]
        yield A
def moments(k):
    return 0 if k%2 else prod(range(1,k,2))
weights=[[(l,moments(i+a)*moments(j+b)) for l,(a,b) in enumerate(grid) if (i+a)%2==0 and (j+b)%2==0] for i,j in grid]
def poly(a=0):
    return [a]+[0]*68
def gram(X):
    Y=[[(i,v) for i,v in enumerate(x) if v] for x in X]
    for x,y in product(Y,repeat=2):
        out=poly()
        for l,v in x:
            i,j=grid[l]
            for k,w in y:
                a,b=grid[k]
                if (i+a)%2==0 and (j+b)%2==0:
                    out[i+j+a+b]+=v*w*moments(i+a)*moments(j+b)
        yield out
def add(t,v):
    for i,a in enumerate(v):t[i]+=a
def mean(x):
    z=poly()
    for q,w in weights[0]:z[sum(grid[q])]+=x[q]*w
    return z
def mult(x,y):
    z=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        if a:
            for j,b in enumerate(y):
                if b:z[i+j]+=a*b
    return z
def data(e,y):
    mats=[blocks(e,y,*c) for c in corners]
    rho=[[[int(a[j][i]*D) for i,j in pairs] for a in A] for A in mats]
    H=solve(mats[0])
    for axis,h in enumerate(H):
        for l,(i,j) in enumerate(pairs):
            assert h[pairs.index((j,i))]==(-1 if axis==1 else 1)*h[l]
            if axis==1 and h[l]:
                assert (i in (1,4,5))!=(j in (1,4,5))
        for sign in (-1,1):
            M=[[F(0)]*8 for _ in range(8)]
            for l,(i,j) in enumerate(pairs):
                z=h[l]*(-1 if axis==1 and i not in (1,4,5) else 1)
                M[i][j]=sign*F(z,D)+(F(1000001,1000000) if i==j else 0)
            for i in range(8):
                assert M[i][i]>0
                for j in range(i+1,8):
                    for k in range(i+1,8):
                        M[j][k]-=M[j][i]*M[i][k]/M[i][i]
    phase=[0,1,0]
    W=[poly() for _ in range(4)];T=[poly() for _ in range(4)]
    local=[[poly() for _ in range(16)] for _ in range(2)]
    shared=[[poly() for _ in range(16)] for _ in range(2)]
    response=[]
    for j in range(3):
        f=[poly() for _ in range(4)];lz=[poly() for _ in range(4)]
        bar=[[[0]*len(grid) for _ in range(4)] for _ in range(4)]
        for perm in permutations(range(3)):
            parity=(-1)**sum(perm[a]>perm[b] for a in range(3) for b in range(a+1,3))
            h=perm[j]
            X=[[[0]*len(grid) for _ in range(4)] for _ in range(4)]
            for power in (1,2):
                M=H[h] if power==1 else mul(H[h],H[h])
                for b,Bmat in enumerate(chain(M,H[perm[1]],order if j==2 else 0)):
                    for a,C in enumerate(chain(Bmat,H[perm[0]],order-b if j else 0)):
                        l=grid.index((a,b))
                        ph=phase[h]*power+a*(1+phase[perm[0]])+b*(1+phase[perm[1]])
                        for k in range(4 if power==1 else 1):
                            r=perm[k-1]+1 if k else 0
                            sign=[1,0,-1,0][(ph+int(r==2))%4]
                            if not sign:continue
                            exps=[a,b,0]
                            exps[j]+=power
                            if k:exps[k-1]+=1
                            avg=1 if all(t%2==0 for t in exps) else parity if all(t%2 for t in exps) else 0
                            for z in range(4):
                                v=sign*sum(q*w for q,w in zip(C,rho[z][r]))//D
                                if power==2:
                                    W[z][a+b]+=v*moments(a)*moments(b)
                                else:
                                    X[k][z][l]=v
                                    bar[k][z][l]+=avg*v
            if h==2:
                for z in range(4):
                    add(f[z],mean(X[0][z]))
                    add(lz[z],mean(X[j+1][z]))
            for k in range(4):
                L=local[int(k>0)]
                for l,v in enumerate(gram(X[k])):add(L[l],v)
        for k in range(4):
            L=shared[int(k>0)]
            for l,v in enumerate(gram(bar[k])):add(L[l],v)
            av=[mean(x) for x in bar[k]]
            for l,(a,b) in enumerate(product(av,repeat=2)):
                add(L[l],[(B-1)*v for v in mult(a[:35],b[:35])])
        response.append(([mean(row) for row in bar[j+1]],f,lz))
        for z in range(4):
            add(T[z],mean(bar[j+1][z]))
    return response,W,[[[N*i-6*B*j for i,j in zip(u,v)] for u,v in zip(a,b)] for a,b in zip(shared,local)]
V=F(25,4)
scale=5
noise=F(1,4)
L=F(1000001,1000000)*F(1005,1000)
R=F(56235,1000000)
assert R**4*100000>1
assert F(2**70*moments(70),factorial(35)**2)*(2*L/scale)**70*L**4<F(1,10**15)**2
assert len(grid)==630 and moments(68)<10**50
assert 600*R*L<35 and 349**2>2*97*(600*L**2+V+noise)
def expfloor(x):
    return sum(F(x**j,factorial(j)) for j in range(400))
assert expfloor(97)>1*10**42
z=F(1,10**21)
assert 26*3*z*(1+z)/(1-z)**3<100*z
alpha=2*V*F(6,768)**2
assert alpha*512**2>=200 and alpha*1024>F(1,2)
assert expfloor(200)>10**85
assert (25*2*384/F(384)+R)**2<2600
assert 2*2600*250*210*z<F(1,10**10)
def sc(v,c):
    return [a*c for a in v]
def shift(v):
    return [sum(v[i]*comb(i,j) for i in range(j,len(v))) for j in range(len(v))]
def rad(v,r):
    z=0
    for a in reversed(v[1:]):z=(z+abs(a))*r
    return z
d=18*D
def training(e,y):
    M=blocks(e,y,*corners[0])
    H=solve(M)
    def h(j,i,k):
        return H[j][pairs.index((i,k))]
    u,w=[h(0,i,6) for i in (4,5)]
    assert u*w>0
    for i,j in product(range(4,7),repeat=2):
        assert h(1,i,j)==(1 if i<6 else -1)*h(0,i,j)
        if i<6 and j<6:assert h(0,i,j)==0
    assert h(0,6,6)==0
    x,y1=h(0,1,2),h(0,1,3)
    assert x*y1!=0
    for i,j in product(range(1,4),repeat=2):
        assert h(1,i,j)==(1 if i==1 else -1)*h(0,i,j)
        if (i==1)==(j==1):assert h(0,i,j)==0
    assert x*(h(2,3,2)*x+h(2,3,3)*y1)!=y1*(h(2,2,2)*x+h(2,2,3)*y1)
    for j in range(3):
        for i in (4,5,6):
            assert h(j,i,4)*w-h(j,i,5)*u==((w,-u,0)[i-4]*D if j==2 else 0)
    for i,k in product((4,5),repeat=2):
        assert M[0][i][k]==M[3][i][k]
    a=(w*w*M[0][4][4]+u*u*M[0][5][5])/(u*u+w*w)
    b=2*u*w*M[0][4][5]/(u*u+w*w)
    assert 0<4*b<a<F(1,10)
    var=(a-b)*(1-a+b)/b**2
    bound=(1-a)/b
    print('a b millionths, variance and range upper',int(a*10**6),int(b*10**6),int(var)+1,int(bound)+1)
    assert M[0][0][0]>F(1,4)
    assert h(2,0,0)<0
    return F(int(var)+1),bound,a-b,b

B=83
m=N//B
from math import gcd
class P:
    def __init__(self,v,q=1):
        self.v,self.q=v,q
        while len(v)>1 and not v[-1]:v.pop()
    def __add__(self,b):
        if not isinstance(b,P):b=P([b.numerator],b.denominator)
        g=gcd(self.q,b.q)
        a=sc(self.v,b.q//g)+[0]*max(0,len(b.v)-len(self.v))
        add(a,sc(b.v,self.q//g))
        return P(a,self.q*(b.q//g))
    __radd__=__add__
    def __neg__(self):return P(sc(self.v,-1),self.q)
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if isinstance(b,P):return P(mult(self.v,b.v),self.q*b.q)
        return P(sc(self.v,b.numerator),self.q*b.denominator)
    __rmul__=__mul__
    def __truediv__(self,b):return self*F(1,b)
    def at(self,c):
        s=0
        for i,v in enumerate(reversed(self.v)):s=s*c.numerator+v*c.denominator**i
        return F(s,self.q*c.denominator**(len(self.v)-1))
c=P([0,1])
X=root(F(1,100000))
def make(u,v):
    U=[(4-u)*(4-v),(4-u)*v,u*(4-v),u*v]
    def mix(A,weights,den):
        return P([sum(x*y for x,y in zip(row,weights)) for row in zip(*A)],den)
    W=[i*j for i,j in product(U,repeat=2)]
    K0=F(3*B*13,2*N*N)+c*c*(mix(w,U,16*N*d)*3+mix(a,W,256*36*B*N*D**2))
    K1=c*c*mix(b,W,256*108*B*N*D**2)
    h=h0-dtag*(F((4+u)*(4+v),16)-1)
    resp=[(mix(r,U,96*D),mix(f,U,32*D),mix(l,U,32*D)) for r,f,l in response]
    t,f,l=[sum(col)/3 for col in zip(*resp)]
    mu=[c*r for r,_,_ in resp]
    cov=[c*h*((1-u)/3-r)/m for r,u,_ in resp]
    def matrix(x):
        K=K0+K1*x
        S=h*(1-h-h*x/3)/m
        M=sum(v*v for v in mu)*x/3
        C2=sum(v*v for v in cov)*x/3
        MC=sum(u*v for u,v in zip(mu,cov))*x/3
        Q=h*(h*x/9+(1-h-h*x/3)/N)
        H=h*(c*t*x/3+c*(1-f-l*x/3)/N)
        J=h*(1-2*h)*c*t*x/(3*N)
        V=S*(K-M/B)/(B-1)+C2/(B*(B-1))
        return [[K,MC/B,-H,-c*t*x],[MC/B,V,-J,0],[-H,-J,Q,h*x/3],[-c*t*x,0,h*x/3,x]]
    return h,matrix
def point(u,v,gain):
    h,M=make(u,v)
    L=[[F(int((z.at(gain) if isinstance(z,P) else z)*10**22),10**22) for z in row] for row in M(X)]
    for row in L:row[1]+=h*row[0]
    L[1]=[q+h*r for q,r in zip(L[1],L[0])]
    return L
def solveq(M,n):
    a=[row[:n]+[-row[-1]] for row in M[:n]]
    for j in range(n):
        assert a[j][j]>0
        a[j]=[v/a[j][j] for v in a[j]]
        for i in range(n):
            if i!=j:a[i]=[v-a[i][j]*u for u,v in zip(a[j],a[i])]
    return [row[-1] for row in a]+[0]*(3-n)+[1]
def risk(M,z):
    return sum(z[i]*z[j]*M[i][j] for i,j in product(range(4),repeat=2))
def bern(q):
    # Homogeneous Horner in the two barycentric coordinates.
    v=[q.v[-1]]
    den=1
    for i,z in enumerate(reversed(q.v[:-1]),1):
        den*=1000
        v=[(997*v[j] if j<i else 0)+(1003*v[j-1] if j else 0)+den*z*comb(i,j) for j in range(i+1)]
    return max(F(x,den*q.q*comb(len(v)-1,j)) for j,x in enumerate(v))
def inverse(n):
    T=[[F(comb(n,j)*i**j*(n-i)**(n-j),n**n) for j in range(n+1)]+[F(i==j) for j in range(n+1)] for i in range(n+1)]
    for k in range(n+1):
        T[k]=[x/T[k][k] for x in T[k]]
        for i in range(n+1):
            if i!=k:T[i]=[x-T[i][k]*y for x,y in zip(T[i],T[k])]
    return [row[n+1:] for row in T]
def upper(nodes,coeff,frac):
    tab={}
    for (u,v),(h,matrix) in nodes.items():
        aa,k,ll,_=coeff
        z=[aa+h*k,k,ll,1]
        for j in range(3):
            tab[u,v,j]=risk(matrix(X*frac*j/2),z)
    for axis,n in enumerate((4,4,2)):
        inv=inverse(n)
        tab={key:sum(tab[key[:axis]+(i,)+key[axis+1:]]*x for i,x in enumerate(inv[key[axis]]) if x) for key in tab}
    return [(bern(q),key) for key,q in tab.items()]
fits=[
[(629203736,1037913,512155312,2489419056,0),(631504952,1027459,513112493,2371205976,-43212877)],
[(701114594,983223,439592008,1950115040,0),(703339993,973655,440465166,1861500499,-37436374)]]
def mix(A,Z,t):return [[x*(1-t)+y*t for x,y in zip(r,s)] for r,s in zip(A,Z)]
# Uniform finite-register and midpoint transfer, for unit augmented vectors.
T=1152
L0=F(1000001,1000000)*F(1005,1000)
assert m*L0*F(56235,10**6)<68
s2=m*L0**2+F(13,2)
assert 508**2>2*97*s2 and expfloor(97)>10**42
assert F(25,2)*F(6*512,T)**2>88 and F(25,2)*F(6,T)**2*1024>F(1,6)
assert expfloor(88)>10**38
assert F(84,10**38)<F(1,10**18)**2
# A noncentral tile of radius j has probability at most 6 exp(-97j^2).
z0=F(1,10**21)
assert 26*3*z0*(1+z0)/(1-z0)**3<F(1,10**19)
assert 2*3*F(48,100)**2+1+F(4,1000)<4
assert 8*(1207**4+3*F(13,2)**2)<15*m**4
assert 8*(4*9*15+16)<5000
assert 5000*6*B*F(1,10**42)<F(2,10**18)**2
alias=8*B*F(2,10**18)+F(2,10**18)
assert 16*3*F(48,100)**2+8*F(4,1000)<12
assert 16*F(22,7)**2+4*F(22,7)+1<200
mesh=F(3*B*200,24*2**60)
assert alias+mesh<F(1,10**14)
# Gaussian frequency population and carries.
pi=F(22,7)
def elow(x):
    return sum((-x)**j/F(factorial(j)) for j in range(10))
mass=sum(elow(F(25,2)*(2*pi*k/T)**2) for k in range(-64,65))
assert mass>F(1, F(15,1000))
changes=sum(F(1,2**j)+F(15,1000) for j in range(10))-F(15,1000)
assert changes<F(214,100)
old=F(65,1000)
assert (68**2+s2)/m**2+F(1,10**14)<old**2
move=F(31,100)
assert (pi/2)**2*old**2+F(48,100)**2*changes/10<(move-old)**2
q=F(15*m,4)*F(7,10**6)**2
assert F(174,100)**2>3
print('transfer upper 1e-14, carry sum thousandths upper',int(changes*1000)+1)

for idx,(e,y) in enumerate([(F(9,10),F(157,200)),(F(1),F(33,40))]):
    _,_,h0,dtag=training(e,y)
    response,w,(a,b)=data(e,y)
    nodes={(u,v):make(u,v) for u,v in product(range(5),repeat=2)}
    for g,beta in corners:
        mat=blocks(e,y,g,beta)
        H=exactsolve(mat)
        info=sum(v*mat[t+1][i][j] for t,row in enumerate(H) for v,(i,j) in zip(row,pairs))/3
        assert info+F(1,10**90)<F([288,329][idx],1000)
        U=[row[:] for row in mat[0]]
        for j in range(8):
            U[j][j]-=F(1,10**8)
            assert U[j][j]>0
            for r,t in product(range(j+1,8),repeat=2):
                U[r][t]-=U[r][j]*U[j][t]/U[j][j]
    for dim,(_,_,i,j,l) in enumerate(fits[idx],2):
        coeff=[F(q,10**8) for q in (i,j,l)]+[1]
        def slope(h,M):
            return -(coeff[0]+coeff[1]*h)*M(X)[0][3]/X-coeff[2]*h/3
        tab={key:-slope(*node) for key,node in nodes.items()}
        for axis in (0,1):
            inv=inverse(4)
            tab={key:sum(tab[key[:axis]+(i,)+key[axis+1:]]*x for i,x in enumerate(inv[key[axis]]) if x) for key in tab}
        rho=-max(bern(v) for v in tab.values())-F(1,10**11)
        print('dim',dim,'rho',int(rho*10**6))
        assert F(56234,10**6)**4*100000<1 and rho>0
        controls=upper(nodes,coeff,1)
        margin=F(2,10**12)*sum(t*t for t in coeff)
        caps=[max(v for v,key in controls if key[2]==j)+margin for j in range(3)]
        assert caps[0]<caps[1]<caps[2]<F(14,1000)**2
        # Radius coordinate u=r/R. Bound raw risk by top-slope*(1-u^2).
        top=caps[2]
        slope=min(top-caps[0],2*(top-caps[1]))
        shift=F(8,1000)
        u0=F(56234,10**6)
        H=F([288,329][idx],1000)
        z=shift**2/(1-R**2)
        rem=(1+z)**m-1-m*z
        batch=1+m*z*H+rem
        # Round the one-batch bound outward before exponentiation.
        price=F(int(batch*10**12)+1,10**12)**B
        a1=rho*u0
        d1=R-rho*shift
        assert 0<d1<a1
        fac=(1-3*B*q)/price
        def saving(u):
            return slope*(1-u*u)+fac*max(0,a1*u-d1)**2
        assert fac*a1*a1>slope
        u=min(F(1),fac*a1*d1/(fac*a1*a1-slope))
        assert u>=d1/a1
        credit=saving(u)
        G=[F(61,10),F(54,10)][idx]
        aa,k,ll,_=coeff
        assert aa+k<31 and (aa+k*h0)**2+k*k/(4*m*(B-1))<G**2
        faults=3*(G**2*move**2*q/B+31**2*q*q)+2*F(14,1000)*F(174,100)*G*move*q
        tv=4*R**2*F(2,10**5)
        high=top-credit+faults+tv+F(1,10**10)
        print('price millionths upper',int(price*10**6)+1,'raw top, slope lower, boundary and uniform credits lower, projected upper in trillionths',int(top*10**12)+1,int(slope*10**12),int(saving(1)*10**12),int(credit*10**12),int(high*10**12)+1)
        assert high<top-F(9,10**7) and credit>F(12,10**7)
