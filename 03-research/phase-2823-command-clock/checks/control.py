from fractions import Fraction as F
from math import factorial as fac,comb
short=[[-1268702, -5569513, -9432126, -8623035, -5011189, -2105203, -397223, -30602, -858413, -889856, 250416, 570069, -38236, -186854], [60898, -5233027, -7850252, 1611759, 12555958, 13710878, 8658301, 1928090, -3975504, -3522860, 1441569, 2438469, -106751, -738137]]
raw=[]
for x in short:
    y=x+[0]*4
    for k in (0,1):
        i=len(x)+k
        t0=lambda j:(j+1)*(j+2)
        z=lambda j:(-1)**(j//2)*(2*j+3)
        h=sum(z(j)*x[j] for j in range(k,len(x),2))
        l=sum(z(j)*t0(j)*x[j] for j in range(k,len(x),2))
        y[i]=F(l-h*t0(i+2),z(i)*(t0(i+2)-t0(i)))
        y[i+2]=(-h-z(i)*y[i])/z(i+2)
    raw.append(y)
from math import isqrt
M=128
K=20
Q=2**46
H=2**84
S=H*M**19
I=range(2)
O=(0,0)
def add(*v):return (sum(x for x,y in v),sum(y for x,y in v))
def neg(z):return -z[0],-z[1]
def star(z):return z[0],-z[1]
def scale(z,k):return z[0]*k,z[1]*k
def div(z,k):return z[0]//k,z[1]//k
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def sq(z):return z[0]**2+z[1]**2
def solve(X,Y):
    a,b,c,d=X
    det=add(mul(a,d),neg(mul(b,c)))
    def rat(x):return div(scale(mul(x,star(det)),S),sq(det))
    return [rat(add(mul(d,Y[0]),neg(mul(b,Y[1])))),rat(add(mul(a,Y[1]),neg(mul(c,Y[0]))))]
U=[[F(x+y,10**7) for x,y in zip(v+[0,0],[0,0]+v)] for v in raw]
def dot(x,y):return sum(a*b/(2*i+1) for i,(a,b) in enumerate(zip(x,y)))
U[1]=[y-dot(U[0],U[1])*x/dot(U[0],U[0]) for x,y in zip(*U)]
def weights(v):
    return [(-1 if x<0 else 1)*isqrt(int(F(16,245)*x*x*H*H/dot(v,v))) for x in v]
# i^j P_j(2t-1), expansion in (1-t)
def poly(v):
    return [add(*(scale([(1,0),(0,1),(-1,0),(0,-1)][j%4],(-1)**k*comb(j,k)*comb(j+k,k)*v[j]) for j in range(k,20))) for k in range(20)]
base=[poly(weights(v)) for v in U]
def local(h):
    return [[add(*(scale(base[i][k],comb(k,j)*h**(k-j)*M**(19-k)) for k in range(j,20))) for i in I] for j in range(20)]+[[O,O] for _ in range(K+3)]
def rhs(q,n,i):return add(scale(q[n+1][i],-M*(n+1)),div(scale(q[n][i],-49),8))
def generate(q,x):
    X=[x];D=[]
    for n in range(K+1):
        Y=[add(rhs(q,n,i),neg(div(add(*(mul(X[j][2*i+l],D[n-j][l]) for j in range(1,n+1) for l in I)),S))) for i in I]
        D.append(solve(X[0],Y))
        X.append([div(add(*(mul(q[j][i],star(D[n-j][l])) for j in range(n+1))),S*M*(n+1)) for i in I for l in I])
    return X,[[div(scale(z,Q),S) for z in row] for row in D]
X0=[(S,0),O,O,(S,0)]
data=[]
for h in range(M):
    q=local(h)
    X,D=generate(q,X0)
    X0=[add(*col) for col in zip(*X)]
    data.append((q,X,D))
data[0][2][:2]=[[O,O],[O,O]]
for h,(q,X,D) in enumerate(data):
    for i in I:
        a,b=[data[h+1][2][k][i] if h+1<M else O for k in I]
        r=add(a,neg(add(*(d[i] for d in D))))
        s=add(b,neg(add(*(scale(d[i],j) for j,d in enumerate(D)))))
        D[2][i]=add(D[2][i],scale(r,3),neg(s))
        D[3][i]=add(D[3][i],s,scale(r,-2))
def up(row):return isqrt(sum(sq(z) for z in row))+1
peak=slew=err=0
X0=[(S,0),O,O,(S,0)]
d0=d1=[O,O]
for h,(q,X,D) in enumerate(data):
    assert X[0]==X0 and D[0]==d0 and D[1]==d1
    X0=[add(*col) for col in zip(*X)]
    d0=[add(*col) for col in zip(*D)]
    d1=[add(*(scale(x,j) for j,x in enumerate(col))) for col in zip(*D)]
    peak=max(peak,sum(map(up,D)))
    slew=max(slew,M*sum(j*up(row) for j,row in enumerate(D)))
    e=0
    for n in range(2*K+2):
        row=[]
        for i in I:
            for l in I:
                val=scale(X[n+1][2*i+l],-M*(n+1)*Q) if n<=K else O
                row.append(add(val,*(mul(q[n-j][i],star(D[j][l])) for j in range(K+1) if 0<=n-j<20)))
            val=scale(rhs(q,n,i),Q) if n<20 else O
            row.append(add(val,*(neg(mul(X[n-j][2*i+l],D[j][l])) for j in range(K+1) if 0<=n-j<len(X) for l in I)))
        e+=up(row)
    err=max(err,e)
assert d0==d1==[O,O]
print(M,K,peak//Q+1,slew//Q+1,err*10**12//(S*Q)+1)
def bern(row):
    k=len(row)-1
    return max(sum(a*a for i in I for l in I for a in [sum(F(comb(j,r),comb(k,r))*row[r][i][l] for r in range(j+1))]) for j in range(k+1))
bp=bs=0
for _,_,D in data:
    bp=max(bp,bern(D))
    bs=max(bs,bern([[scale(x,j*M) for x in r] for j,r in enumerate(D)][1:]))
print('Bernstein peak and slew below',isqrt(int(bp))//Q+1,isqrt(int(bs))//Q+1)
assert bp<19**2*Q**2 and bs<915**2*Q**2
assert all(abs(y)<2**63 for _,_,D in data for pair in D for z in pair for y in z)
assert all(x%8==0 for col in base for z in col for x in scale(z,M**19))
assert err*10**9<S*Q
match=F(40,H)
assert 2*match+F(1,10**9)+F(7,2)*match<F(2,10**9)
assert F(2,10**9)+F(142,100)*F(1,10**6)<F(15,10**7)
assert F(2,10**9)+F(1,10**6)<F(2482,600000000)
from math import lcm
def vector(row):return tuple(x for z in row for x in z)
def diff(D):
    return [tuple(-M*(j+1)*x for x in row) for j,row in enumerate(D[1:])]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def bounds(cap,order):
    points=[]
    degree=K-order
    denom=lcm(*(comb(degree,j) for j in range(degree+1)))
    for h,(_,_,D) in enumerate(data):
        X=list(map(vector,D))
        if order:X=diff(X)
        Y=diff(X)+[(0,)*4]
        def elevated(A,j):
            return [sum(x*comb(j,k)*(denom//comb(degree,k)) for k,x in enumerate(v[:j+1])) for v in zip(*A)]
        for j in range(degree+1):
            x,y=elevated(X,j),elevated(Y,j)
            a,b,c=dot(y,y),dot(x,y),dot(x,x)-(cap*Q*denom)**2
            assert c<0
            if a:
                r=(isqrt((b*b-a*c)*10**18)-b*10**9)//a
                points.append((r,h,j))
    print('cap',cap,'feasible billionths',min(points),'endpoint',min(u for u in points if u[2] in (0,degree)))
    if order:assert [v for v in points if v[0]==10992601]==[(10992601,127,19)]
    return min(points)[0],min(u for u in points if u[2] in (0,degree))[0]
assert bounds(31,0)[0]>25000000
assert bounds(2482,1)==(10992601,10992601)
X=diff(list(map(vector,data[-1][2])))
Y=diff(X)
axis=[sum(v) for v in zip(*Y)]
length=isqrt(dot(axis,axis))+1
def mean(A,width):
    return sum(F(dot(axis,v),length*Q)*sum(comb(j,k)*(-M*width)**k*F(60,(k+3)*(k+4)*(k+5)) for k in range(j+1)) for j,v in enumerate(A))
for width in [F(i,10000) for i in (8,12,16,20,25,30,40,50)]:
    eps=F(1,10**6)
    den=mean(Y,width)-60*eps/width**3
    if width==F(1,500):assert den>0 and (2482+6*eps/width**2-mean(X,width))/den<F(12421828,10**9)
    if den>0:print(width,int((2482+6*eps/width**2-mean(X,width))/den*10**9)+1)
def energy(order):
    total=0
    for _,_,D in data:
        Z=list(map(vector,D))
        if order:Z=diff(Z)
        total+=sum(F(dot(x,y),i+j+1) for i,x in enumerate(Z) for j,y in enumerate(Z))
    return total/(M*Q**2)
print('rms upper',*[isqrt(int(energy(i)))+1 for i in I])
assert energy(0)<81 and energy(1)<208**2
grid=2**32
gain=F(5,10**8)
relative=F(2,10**7)
tau=F(1,96)
assert 9*gain+tau*(gain+relative)*208+(1+gain)*F(2,grid)<F(1,10**6)
pi0=F(31415926,10**7);pi1=pi0+F(1,10**7)
for n in (10992601,10992602,12421828):
    print('frequency GHz at 2ps, millionth bounds',n,int(250*10**15/(pi1*n)),int(250*10**15/(pi0*n))+1)
output=[]
last=(0,)*4
for h,(_,_,D) in enumerate(data):
    Z=list(map(vector,D))
    Y=diff(Z)+[(0,)*4]
    B=[]
    for j in range(K+1):
        row=tuple(round(sum(F(grid*comb(j,i)*(96*Z[i][l]+Y[i][l]),96*Q*comb(K,i)) for i in range(j+1))) for l in range(4))
        assert dot(row,row)<(31*grid)**2
        if j==0:assert row==last
        else:
            delta=tuple(x-y for x,y in zip(row,last))
            assert (K*M)**2*dot(delta,delta)<(2482*grid)**2
        last=row
        output.append((h,j,*row))
assert last==(0,)*4

from fractions import Fraction as F
from math import comb,isqrt,lcm
rows=[list(r) for r in output]
assert len(rows)==128*21
cells=[]
for i in range(128):
    a=rows[i*21:(i+1)*21]
    assert all(r[:2]==[i,j] for j,r in enumerate(a))
    cells.append([[comb(20,k)*sum((-1)**(k-j)*comb(k,j)*a[j][l] for j in range(k+1)) for l in range(2,6)] for k in range(21)])
def test(sub):
    N=128*sub
    den=lcm(*range(1,25))**2*4**22
    mom=[(4**(k+2)+2-2*3**(k+2))*(den//(4**(k+2)*(k+1)*(k+2))) for k in range(21)]
    assert mom[0]==0 and 32*mom[1]==den
    scale=2**32*den*sub**20
    losses=[]
    for j in range(sub):
        w=[sub**(20-k)*sum(comb(k,p)*j**(k-p)*mom[p] for p in range(k+1)) for k in range(21)]
        for cell in cells:
            z=[sum(cell[k][l]*w[k] for k in range(21)) for l in range(4)]
            losses.append(max(0,isqrt(sum(x*x for x in z))-scale//2**31))
    unit=F(1,scale*N)/(F(1,4)+F(N,96))
    return [[int(x*unit*10**15) for x in losses[i::128]] for i in range(128)]
grids=list(map(test,range(1,13)))
eps=236*10**9
def bound(cap):
    total=sum(max(sum(min(x,cap) for x in grid[i]) for grid in grids) for i in range(128))
    return (total-eps+cap-1)//cap,cap,total
K,cap,total=max(bound(10**7*i) for i in range(1,301))
assert total-(K-1)*cap>eps and K>96
print('necessary interior updates, cap and sum in 1e-15',K,cap,total)
assert (K,cap,total)==(402,1080000000,669285336553)
hk=F(662607015,13806490)
Tmin=F((K-1)*1000,20)
assert Tmin==20050 and hk/100/Tmin<F(24,10**6)
Tmax=hk
assert Tmax<48 and (K-1)*1000/Tmax>8355
assert F(96000,1)/(2*F(22,7)*Tmax)>318
print('at 20 GS/s T strictly above ps',Tmin,'electron temperature below 24 microkelvin')
print('at 10 mK required GS/s strictly above 8355, internal pole above 318 GHz')
