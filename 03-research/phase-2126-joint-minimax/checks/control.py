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
        f=lz=0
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
                f+=ev(mean(X[0][0]))/(2*D)
                lz+=ev(mean(X[j+1][0]))/(2*D)
            for k in range(4):
                L=local[int(k>0)]
                for l,v in enumerate(gram(X[k][:1])):add(L[l],v)
        for k in range(4):
            L=shared[int(k>0)]
            for l,v in enumerate(gram(bar[k][:1])):add(L[l],v)
            av=[mean(x) for x in bar[k]]
            for l,(a,b) in enumerate(product(av,repeat=2)):
                add(L[l],[(B-1)*v for v in mult(a[:35],b[:35])])
        response.append((ev(mean(bar[j+1][0]))/(6*D),f,lz))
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
c=F(997,1000)
def ev(a):
    t=0
    for v in reversed(a):t=v+c*t
    return t
def matrix(x):
    K=F(3*B*13,2*N*N)+c*c*(3*ev(w[0])/(N*d)+(3*ev(a[0])+x*ev(b[0]))/(108*B*N*D**2))
    S=h*(1-h-h*x/3)/m
    M=sum(v*v for v in mu)*x/3
    C2=sum(v*v for v in cov)*x/3
    MC=sum(u*v for u,v in zip(mu,cov))*x/3
    P=h*(h*x/9+(1-h-h*x/3)/N)
    H=h*(c*t*x/3+c*(1-f-l*x/3)/N)
    J=h*(1-2*h)*c*t*x/(3*N)
    V=S*(K-M/B)/(B-1)+C2/(B*(B-1))
    return [[K,MC/B,-H,-c*t*x],[MC/B,V,-J,0],[-H,-J,P,h*x/3],[-c*t*x,0,h*x/3,x]]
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
for e,y in [(F(9,10),F(157,200)),(F(1),F(33,40))]:
    _,_,h,dtag=training(e,y)
    resp,w,(a,b)=data(e,y)
    t,f,l=[sum(v)/3 for v in zip(*resp)]
    mu=[c*r for r,_,_ in resp]
    cov=[c*h*((1-u)/3-r)/m for r,u,_ in resp]
    X=root(F(1,100000))
    M=matrix(X)
    for n in (2,3):
        z=solveq(M,n)
        print('coefficients millionths', [int(v*10**6) for v in z[:3]])
        print('risk trillionths',[int(risk(matrix(x),z)*10**12) for x in (0,X/2,X)])
        # Loewner error envelope includes radius rounding.
        delta=F(1,10**12)
        lower=[[(v-delta if i==j else v) for j,v in enumerate(row)] for i,row in enumerate(M)]
        lo=risk(lower,solveq(lower,n))
        a0,a1,a2=[risk(matrix(x),z) for x in (0,X/2,X)]
        control=2*a1-(a0+a2)/2
        assert a0<control<a2
        hi=a2+delta*sum(v*v for v in z)
        print('minimax trillionths outward',lo*10**12//1,hi*10**12//1+1)
        if n==2:baseline=lo
        else:
            assert hi<baseline-F(55,10**9)
            print('saving trillionths lower',(baseline-hi)*10**12//1)
