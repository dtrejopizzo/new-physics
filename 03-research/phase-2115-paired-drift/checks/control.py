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
N=96000
p=100000-N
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
def gram(X):
    Y=[[sum(x[l]*w for l,w in row) for row in weights] for x in X]
    return [sum(a*b for a,b in zip(x,y)) for x in X for y in Y]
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
    W=[0]*4;T=[0]*4
    local=[[0]*16 for _ in range(2)]
    shared=[[0]*16 for _ in range(2)]
    for j in range(3):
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
                                    W[z]+=v*moments(a)*moments(b)
                                else:
                                    X[k][z][l]=v
                                    bar[k][z][l]+=avg*v
            for k in range(4):
                L=local[int(k>0)]
                for l,v in enumerate(gram(X[k])):L[l]+=v
        for k in range(4):
            L=shared[int(k>0)]
            for l,v in enumerate(gram(bar[k])):L[l]+=v
            av=[sum(x[q]*w for q,w in weights[0]) for x in bar[k]]
            for l,(a,b) in enumerate(product(av,repeat=2)):
                L[l]+=(B-1)*a*b
        for z in range(4):
            T[z]+=sum(bar[j+1][z][l]*w for l,w in weights[0])
    return [F(t,18*D) for t in T],[F(w,18*D) for w in W],[[F(u,36*B*D**2)-F(v,6*N*D**2) for u,v in zip(a,b)] for a,b in zip(shared,local)]
def evalat(d,u,v,x):
    t,w,(a,b)=d
    r=[(1-u)*(1-v),(1-u)*v,u*(1-v),u*v]
    T=sum(i*j for i,j in zip(r,t))
    W=sum(i*j for i,j in zip(r,w))
    K=3*W/N+F(3*B*(V+noise),N*N)+sum(i*j*(l+x*m/3) for (i,j),l,m in zip(product(r,repeat=2),a,b))
    return T,W,K
def risk(t,w,k,x,A,C):
    G=A+C*t
    return x-2*x*t*G+k*(G**2+C*C*(w-t*t)/p)
def bern(d,x,A,C):
    t,w,(a,b)=d
    R=[[0]*5 for _ in range(5)]
    for i,j,h,l in product(range(4),repeat=4):
        m=4*i+j
        K=3*w[i]/N+F(3*B*(V+noise),N*N)+a[m]+x*b[m]/3
        z=x-2*x*t[h]*(A+C*t[l])+K*((A+C*t[h])*(A+C*t[l])+C*C*(w[h]-t[h]*t[l])/p)
        u=sum(q//2 for q in (i,j,h,l))
        v=sum(q%2 for q in (i,j,h,l))
        R[u][v]+=z/(comb(4,u)*comb(4,v))
    return R
V=F(25,4)
scale=5
noise=F(1,4)
L=F(1000001,1000000)
R=F(57,1000)
assert R**4*100000>1
assert F(2**70*moments(70),factorial(35)**2)*(2*L/scale)**70*L**4<F(1,10**15)**2
assert len(grid)==630 and moments(68)<10**50
assert 600*R*L<35 and 349**2>2*99*(600*L**2+V+noise)
def expfloor(x):
    return sum(F(x**j,factorial(j)) for j in range(400))
assert expfloor(99)>10**42
z=F(1,10**21)
assert 26*3*z*(1+z)/(1-z)**3<100*z
alpha=2*V*F(6,768)**2
assert alpha*512**2>=200 and alpha*1024>F(1,2)
assert expfloor(200)>10**85
assert (25*2*384/F(384)+R)**2<2600
assert 2*2600*250*210*z<F(1,10**10)
for e,y in [(F(9,10),F(157,200)),(F(1),F(33,40))]:
    B=160
    assert all(F(141,1000)<t<F(239,1000) for t in data(e,y)[0])
for B,m,base,target in [(160,600,207390,14410),(250,384,185779,13640)]:
    G=F(63,10)
    assert (F(79,10)-12*F(14,100))**2+144*L**2/4000<G**2
    assert (F(353,50)-10*F(14,100))**2+100*L**2/4000<G**2
    delta=F(7,10**6)
    # drift difference and independent zero-mean kick RMS both bounded by delta
    q=F(5*m,4)*3*delta**2
    a=G*384/m
    bias=F(7,2)*a*q
    extra=2*F(15,1000)*bias+bias*bias+12*a*a*q/B
    offset=4*R**2*F(12*B,2**36)+4*R*F(50,2**36*m)
    upper=F(base,10**9)+extra+offset
    print(B,'axis q',q,'extra billionths',int(extra*10**9)+1,'RMS millionths',isqrt(int(upper*10**12))+1,target)
    assert upper<F(target,10**6)**2
    gates=3*B*(10149+10)+96000*(521+60)+4000*59
    assert gates*F(1,10**13)<F(1,100000)
    assert 2*m*L**2+13<1250
    assert 256**2>2*50*(m*L**2+V+noise)
    assert 2*B/expfloor(50)<F(1,10**15)
    assert 144*L**2/(4000*3**2)<F(1,200)
    assert F(64,m)>R
    assert F(1,2)*F(56,1000)**2>F(target,10**6)**2
    print('count',gates,'dephasing upper per pair',3*delta**2/4)
