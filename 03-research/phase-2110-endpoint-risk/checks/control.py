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
D=10**40
N=88752
p=100000-N
order=12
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
        A=[(v-w)//(20*k) for v,w in zip(mul(H,A),mul(A,H))]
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
                for b,B in enumerate(chain(M,H[perm[1]],order if j==2 else 0)):
                    for a,C in enumerate(chain(B,H[perm[0]],order-b if j else 0)):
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
        for z in range(4):
            T[z]+=sum(bar[j+1][z][l]*w for l,w in weights[0])
    return [F(t,18*D) for t in T],[F(w,18*D) for w in W],[[F(u,36*D**2)-F(v,6*N*D**2) for u,v in zip(a,b)] for a,b in zip(shared,local)]
def evalat(d,u,v,x):
    t,w,(a,b)=d
    r=[(1-u)*(1-v),(1-u)*v,u*(1-v),u*v]
    T=sum(i*j for i,j in zip(r,t))
    W=sum(i*j for i,j in zip(r,w))
    K=3*W/N+F(300,N*N)+sum(i*j*(l+x*m/3) for (i,j),l,m in zip(product(r,repeat=2),a,b))
    return T,W,K
def risk(t,w,k,x,A,C):
    G=A+C*t
    return x-2*x*t*G+k*(G**2+C*C*(w-t*t)/p)
def bern(d,x,A,C):
    t,w,(a,b)=d
    R=[[0]*5 for _ in range(5)]
    for i,j,h,l in product(range(4),repeat=4):
        m=4*i+j
        K=3*w[i]/N+F(300,N*N)+a[m]+x*b[m]/3
        z=x-2*x*t[h]*(A+C*t[l])+K*((A+C*t[h])*(A+C*t[l])+C*C*(w[h]-t[h]*t[l])/p)
        u=sum(q//2 for q in (i,j,h,l))
        v=sum(q%2 for q in (i,j,h,l))
        R[u][v]+=z/(comb(4,u)*comb(4,v))
    return R
assert F(2**26*moments(26),factorial(13)**2)*F(1000001,10**7)**26*F(1000001,10**6)**4<F(4,10**13)**2
err=F(1,10**8)
for e,y,A,C,threshold in [(F(9,10),F(157,200),F(909,100),-20,14410),(F(1),F(33,40),F(882,100),-20,13640)]:
    d=data(e,y)
    for x in [F(0),root(F(1,100000))]:
        R=bern(d,x,A,C)
        for i,j in product(range(2),repeat=2):
            t,w,k=evalat(d,i,j,x)
            assert R[4*i][4*j]==risk(t,w,k,x,A,C)
        hi=max(map(max,R))+err
        lo=R[0][0]-err
        assert hi<F(threshold,10**6)**2
        print(e,'edge' if x else 'center',int(lo*10**9),int(hi*10**9)+1,isqrt(int(hi*10**12))+1,threshold)
        if x:
            t,w,k=evalat(d,0,0,x)
            print('matched oracle diagnostic',int((x-x*x*t*t/k)*10**9))
L=88753
assert N*(F(1000001,10**6)+F(1,2**45))<L
assert (2*L*2**44).bit_length()==62
assert sum(F(5**j,factorial(j)) for j in range(11))>128
tv=F(3*N,40*2**44)+F(6,2**70)
assert 4*F(57,1000)**2*tv<(F(3,10**6)-F(30*2,2000*N))**2
print('persistent bits',3*62,'RMS transfer < 3 millionths')
