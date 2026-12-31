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
    return [[row[k] for row in m] for k in range(20,23)]
lo,hi=F(56234,10**6),F(56235,10**6)
assert lo**4*100000<1<hi**4*100000
eps=F(1,50000)
gain=F(15,100)
assert gain*F(47,100)>hi
assert F(1,100)/N+F(1,100)*hi**2/9+F(9,100)/N<F(22,10000)**2
assert gain*F(174,100)*F(65,1000)+F(22,10000)+F(15,1000)<lo
assert F(174,100)**2>3
step=F(96,100)/(1024*2**30)
assert step<F(1,10**12)
assert F(1,10)+1/F(N)<F(1,6)
err=F(174,100)*(F(1,2*N)+step)
assert F(1,10)-err>hi and (2*err*10)**2<F(4,10**8)
eta=F(4,10**8)*hi**2
assert F(4)*hi**2*eps<F(26,10**8)
for idx,(e,y) in enumerate([(F(9,10),F(157,200)),(F(1),F(33,40))]):
    A=blocks(e,y,*corners[0])
    H=solve(A)
    mat=[row[:] for row in A[0]]
    for i in range(8):
        mat[i][i]-=F(1,10**8)
        assert mat[i][i]>0
        for j,k in product(range(i+1,8),repeat=2):
            mat[j][k]-=mat[j][i]*mat[i][k]/mat[i][i]
    trace=sum(v*A[t+1][i][j] for t,row in enumerate(H) for v,(i,j) in zip(row,pairs))+F(1,10**90)
    lower=9/(N*trace/(1-hi**2)+4*F(22,7)**2/lo**2)
    # Baseline finite nominal upper and coefficients from FR2128G and UB2127F
    raw=F([194154911,169638071][idx],10**12)
    G=F(31)
    q=F(15*1200,4)*F(7,10**6)**2
    assert raw<F(14,1000)**2
    clean=raw+3*G**2*(F(31,100)**2*q/83+q*q)+2*F(14,1000)*F(174,100)*G*F(31,100)*q
    charge=4*hi**2*eps
    floor=eps*(lo**2-eta-clean)
    assert clean+charge<F(15,1000)**2
    print('capture',e,'central trace upper millionths',int(trace*10**6)+1)
    print('clean lower and upper, robust lower and upper trillionths',int(lower*10**12),int(clean*10**12)+1,int((lower+floor)*10**12),int((clean+charge)*10**12)+1)
    print('increment lower and upper trillionths',int(floor*10**12),int(charge*10**12)+1)
    print('absolute gap change trillionths, relative change ppm upper',int((charge-floor)*10**12)+1,int((charge-floor*lower/clean)*10**6/lower)+1)
