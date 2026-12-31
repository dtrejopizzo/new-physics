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
        local=[poly() for _ in range(4)]
        shared=[poly() for _ in range(4)]
        W=[poly() for _ in range(4)]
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
                L=local[k]
                for l,v in enumerate(gram(X[k][:1])):add(L,v)
        for k in range(4):
            L=shared[k]
            for l,v in enumerate(gram(bar[k][:1])):add(L,v)
            av=[mean(x) for x in bar[k]]
            for l,(a,b) in enumerate(product(av[:1],repeat=2)):
                add(L,[(B-1)*v for v in mult(a[:35],b[:35])])
        coeff=[(N*ev(row)-6*B*ev(loc))/(36*B*N*D**2) for row,loc in zip(shared,local)]
        response.append((ev(mean(bar[j+1][0]))/(6*D),f,lz,ev(W[0])/(6*N*D),coeff))
    return response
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
X=root(F(1,100000))
R=F(56235,10**6)
def up(t):return root(t)+1/F(D)
for idx,(e,y) in enumerate([(F(9,10),F(157,200)),(F(1),F(33,40))]):
    _,_,h,_=training(e,y)
    resp=data(e,y)
    for fit in ([[5180000,0,0],[4700000,0,0]][idx],[[4809549,-7642344,-9009112],[4411329,-5593724,-6818008]][idx]):
        alpha,k,ll=[F(i,10**6) for i in fit]
        g=alpha+k*h
        v0=(g*g*L**2+(2*g*abs(ll)*L+ll**2)*h*(1+R))/m+g*g*F(13,2*m*m)
        b=2*(g*L+abs(ll))/m
        D0=g*(F(57,1000)+F(11,1000))
        C=max(D0**2+6*v0,4*D0*b+3*v0+b*b)
        lowers=[]
        for i in range(3):
            Vw=var=K=M=C2=0
            for j,(t,f,l,w,co) in enumerate(resp):
                x=X if i==j else 0
                assert abs(c*t)*R+F(1,10**12)<F(11,1000)
                K0=F(13*B,2*N*N)+c*c*(w+co[0]+X*co[i+1])
                K+=K0
                M+=x*(c*t)**2
                C2+=x*(c*h*((1-f)/3-t)/m)**2
                v=g*g*(K0-x*(c*t)**2)+ll**2*h*(1-h-h*x)/(3*N)-2*g*ll*c*h*(1-f-l*x)/(3*N)
                assert v>0
                var+=v
                Vw+=v*(1 if i==j else F(86,100) if idx==0 else F(80,100))
            rho=g*c*resp[i][0]-ll*h/3
            assert F(77,100)<rho<F(87,100)
            kap=[F(86,100),F(80,100)][idx]
            r=rho-F(1,10**12)
            assert r-2*(1-kap)>2*(1-r) and kap**2*r>2*(1-r)
            assert kap*(2-r)**2>4*(1-r)
            Vw+=F(1,10**10)
            gap=X*(1-rho)**2
            fourth=3*Vw**2+3*C*Vw/B**2
            save=fourth/(16*(gap-F(1,10**12)))
            S=h*(1-h-h*X/3)/m
            dev=abs(k)*up(S*(K-M/B)/(B-1)+C2/(B*(B-1))+F(1,10**13))
            assert K+F(1,10**12)<F(11,1000)**2
            assert h<F(47,1000)
            assert root(gap+var-F(1,10**10)-save)>dev
            lower=(root(gap+var-F(1,10**10)-save)-dev)**2-F(1,10**11)
            lowers.append(lower)
            print(i,*[int(v*10**9) for v in (rho,var,gap,save,lower)])
        print('mean lower billionths',int(sum(lowers)*10**9/3))

        rms=root(sum(lowers)/3)
        comparator=up(F([195247315,170730475][idx],10**12))
        assert rms>comparator
        print('RMS gap millionths lower',int((rms-comparator)*10**6))
