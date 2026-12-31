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
                                    W[z][a+b]+=v*moments(a)*moments(b)
                                else:
                                    X[k][z][l]=v
                                    bar[k][z][l]+=avg*v
            for k in range(4):
                L=local[int(k>0)]
                for l,v in enumerate(gram(X[k])):add(L[l],v)
        for k in range(4):
            L=shared[int(k>0)]
            for l,v in enumerate(gram(bar[k])):add(L[l],v)
            av=[mean(x) for x in bar[k]]
            for l,(a,b) in enumerate(product(av,repeat=2)):
                add(L[l],[(B-1)*v for v in mult(a[:35],b[:35])])
        for z in range(4):
            add(T[z],mean(bar[j+1][z]))
    return T,W,[[[N*i-6*B*j for i,j in zip(u,v)] for u,v in zip(a,b)] for a,b in zip(shared,local)]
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
def certificate(data,X,A,C,direct):
    t,w,(a,b)=data
    k=108*B*N*N*D**3
    denom=k*d*d*p
    def pilot(v):
        return v[:1] if direct else shift(v[:35])
    G=[sc(pilot(v),C) for v in t]
    for v in G:v[0]+=A*d//1000
    second=[]
    for h,l in product(range(4),repeat=2):
        v=sc(mult(G[h],G[l]),p)
        add(v,sc(pilot(w[h]),C*C*d))
        add(v,sc(mult(pilot(t[h]),pilot(t[l])),-C*C))
        second.append(v)
    width=len(second[0])
    out=[[[[0]*width for _ in range(71)] for _ in range(5)] for _ in range(5)]
    linear=[sc(shift([0]+v[:35]),-2*X*p*(k//D)) for v in t]
    for i,j in product(range(4),repeat=2):
        idx=4*i+j
        K=sc(w[i],3*k//(N*d))
        add(K,sc(a[idx],3*N*D))
        add(K,sc(b[idx],X*N))
        K=shift([3*B*13*k//(2*N*N),0]+K)
        for h,l in product(range(4),repeat=2):
            row=out[sum(q//2 for q in (i,j,h,l))][sum(q%2 for q in (i,j,h,l))]
            row[0][0]+=X*(denom//D)
            for dest,s in zip(row,K):
                if s:add(dest,sc(second[4*h+l],s))
            for dest,s in zip(row,linear[h]):
                if s:add(dest,sc(G[l],s))
    return [(v,denom*comb(4,i)*comb(4,j)) for i,row in enumerate(out) for j,v in enumerate(row)]
def envelope(v,h,r,s):
    # dyadic-free integer Horner in the pilot coordinate
    den=s.denominator**(len(v[0])-1)
    weights=[s.numerator**j*s.denominator**(len(v[0])-1-j) for j in range(len(v[0]))]
    coeff=[sum(abs(a)*b for a,b in zip(row,weights)) for row in v]
    coeff[0]+=(v[0][0]-abs(v[0][0]))*den
    return (coeff[0]+rad(coeff,r))/(h*den)
for e,y,A,C,B,target in [(F(9,10),F(157,200),7892,-12,160,14410),(F(1),F(33,40),7057,-10,250,13640)]:
    dat=data(e,y)
    print('pilot increment',[(v[0]-sum(v))*10**6//d for v in dat[0]])
    for direct in (True,False):
        intercept=A+(-C*(dat[0][0][0]-sum(dat[0][0]))*1000//d if direct else 0)
        for X in (0,int(root(F(1,100000))*D)):
            rows=certificate(dat,X,intercept,C,direct)
            v,h=rows[0]
            print(e,direct,intercept,'edge' if X else 'center')
            r=F(3,1000)
            s=F(5,1000)
            cap=max(envelope(z,k,r,s) for z,k in rows)
            m=N//B
            a=F(63,10)*384/m
            q=F(15*m,4)*F(7,10**6)**2
            bias=F(7,2)*a*q
            extra=2*F(15,1000)*bias+bias*bias+12*a*a*q/B
            offset=4*R**2*F(12*B,2**36)+4*R*F(50,2**36*m)
            hi=cap+F(1,10**8)+F(1,10**10)+4*R*R*F(2,100000)+extra+offset
            print('cap',int(cap*10**9)+1,int(hi*10**10)+1,isqrt(int(hi*10**16))+1,target)
            assert hi<F(target,10**6)**2 and cap+F(11,10**9)<F(15,1000)**2
            for t in dat[0]:
                u=t[:1] if direct else shift(t)
                radius=rad(u,s)
                assert F(141,1000)*d<u[0]-radius and u[0]+radius<F(26,100)*d
            assert (F(intercept,1000)+C*F(14,100))**2+C*C*L*L/p<F(63,10)**2
            if X and direct:
                z,k=rows[-1]
                bad=sum(row[0]*F(5,1000)**j for j,row in enumerate(z))/k-F(1,10**8)
                print("upper bath at .005",int(bad*10**9),"worst",int(max(envelope(z,k,F(5,1000),s) for z,k in rows)*10**9))
                t,w,(a0,a1)=dat
                for i in (0,3):
                    j=5*i
                    x=F(X,D)
                    slope=F(sum(t[i]),d)
                    K=3*F(sum(w[i]),N*d)+F(3*B*(V+noise),N*N)+(sum(a0[j])+x*sum(a1[j])/3)/(36*B*N*D**2)

                    cut=F(57,10) if e<1 else F(5)
                    def raw(gain):
                        return x-2*x*slope*gain+K*gain**2
                    step=F(1,20) if i==0 else -F(1,20)
                    err=F(1,10**8)
                    assert raw(cut)-err>F(target,10**6)**2
                    assert raw(cut+step)+err<raw(cut)-err
                    print('fixed gain test',i,cut,int((raw(cut)-err)*10**9))
