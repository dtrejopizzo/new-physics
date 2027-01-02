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
# Forward coordinate x=128t-floor(128t). All state numerators use scale Q.
def act(d,z):
    return [neg(mul(d[i],z[2])) for i in I]+[add(*(mul(star(d[i]),z[i]) for i in I))]
def plus(*rows):return [add(*v) for v in zip(*rows)]
def sm(row,a):return [scale(z,a) for z in row]
def coeff(A,B,n):
    return plus([O]*3,*(act(A[j],B[n-j]) for j in range(max(0,n-len(B)+1),min(n+1,len(A)))))
def step(A,B,n):
    z=coeff(A,B,n)
    if n<len(B):z[2]=add(z[2],scale(B[n][2],-49*Q//8))
    return z
def residual(row,A,n):
    if n+1<len(A):row=plus(row,sm(A[n+1],-M*Q*(n+1)))
    return up(row)
p0=[O,O];x0=[O,O,(Q,0)];g0=h0=[O]*3
N=24
errors=[0]*4
bright=[]
for _,_,D in reversed(data):
    L=[ [add(*(scale(D[j][i],(-1)**n*comb(j,n)) for j in range(n,K+1))) for i in I] for n in range(K+1)]
    P=[p0];X=[x0];G=[g0];Z=[h0]
    for j in range(N):
        v=plus(L[j] if j<=K else [O,O],sm(P[j],-1))
        P.append([div(scale(x,96),M*(j+1)) for x in v])
    A=[plus(v,sm(L[j],-1)) if j<=K else v for j,v in enumerate(P)]
    def equations(j):
        return (sm(A[j],-96*Q) if j<=N else [O,O,O],step(L,X,j),plus(step(L,G,j),coeff(L,X,j)),plus(step(L,Z,j),coeff(A,X,j)))
    for j in range(N):
        for Y,row in zip((X,G,Z),equations(j)[1:]):
            Y.append([div(x,M*Q*(j+1)) for x in row])
    bright.append(F(sum(up([v[2]]) for v in X),Q))
    e=[0]*4
    for j in range(2*N+1):
        for i,(Y,row) in enumerate(zip((P,X,G,Z),equations(j))):
            e[i]+=residual(row,Y,j)
    errors=list(map(max,zip(errors,e)))
    p0,x0,g0,h0=[plus(*Y) for Y in (P,X,G,Z)]
print('residual trillionths',*[v*10**12//Q**2+1 for v in errors])
print('end millionths',*[up(v)*10**6//Q+1 for v in (p0,x0[:2],x0[2:],g0[:2],h0[:2],plus(h0[:2],[div(mul(x0[2],p),-Q*817//8) for p in p0]))])
assert max(errors)*10**8<Q**2
def lengthbox(row,lo,hi):
    assert (lo*Q)**2<10**12*sum(sq(x) for x in row)<(hi*Q)**2
lengthbox(g0[:2],329550,329560)
lengthbox(p0,2815700,2815800)
def root(x):return F(isqrt(int(x*10**24))+1,10**12)
def integral_bound(order):
    s=0
    for _,_,D in data:
        Z=list(map(vector,D))
        if order:Z=diff(Z)
        s+=root(sum(F(dot(x,y),i+j+1) for i,x in enumerate(Z) for j,y in enumerate(Z))/Q**2)
    return s/M
a0=integral_bound(0);a1=integral_bound(1)
print(int(a0*10000)+1,int(a1*10000)+1)
assert a0<F(828,100) and a1<135
assert energy(0)<81
def rowbound(q):
    return max(sum(x*x for i in I for l in I for x in [sum(F(comb(j,r),comb(19,r))*q[r][i][l] for r in range(j+1))]) for j in range(20))
assert max(rowbound(q) for q,_,_ in data)<F(155,1000)*S*S
B=F(7,2)
tau=F(1,96)
A=F(25,10**6)
R0=F(20,10**6)
gate=F(10,10**6)
dL=A*a0+(1+A)*(R0*tau*a1+F(2,2**32))
gL=2*B*tau*gate
def norm2(x):return sum(sq(z) for z in x)
def sqnorm(x):return F(norm2(x),Q**2)
gg,hh=g0[:2],h0[:2]
gain=F(329557,10**6)
print('column norms and cross, 1e-9',int(root(sqnorm(gg))*10**9),int(root(sqnorm(hh))*10**9),int(10**9*F(sum(mul(star(x),y)[0] for x,y in zip(gg,hh)),Q**2)))
print('linear upper, 1e-12',int(max(root(sqnorm(plus(sm(gg,25),sm(hh,i)))) for i in (-20,20))*10**6)+1)
print('bright',int(root(sqnorm(x0[2:]))*10**9))
assert sqnorm(x0[2:])<F(11,1000)**2
assert max(sqnorm(plus(sm(gg,25),sm(hh,i))) for i in (-20,20))<F(8441,1000)**2
assert sqnorm(plus(sm(gg,25),sm(hh,-20)))>F(844,100)**2
assert max(errors)*10**11<120*Q**2
gamma=F(1,4)
speed=F(90)
edge=F(38,1000)
width=B/speed+edge
assert B+speed*gamma<=31 and speed*(1+gamma/edge)<=1179
gp=gamma*(1+gate)
rows=[root(rowbound(q))/S for q,_,_ in reversed(data)]
q=data[-1][0]
coef=[F(up([add(*(scale(q[j][i],(-1)**n*comb(j,n)) for j in range(n,20))) for i in I]),S) for n in range(20)]
assert M==128
tail=(1+A)*(R0*tau*(F(2816,1000)+38*R0)+F(2,2**32)*tau*(1+R0))
assert 2*19*R0<1

extra=tau*a1*R0*(A+2*R0)+(1+A)*F(2,2**32)+dL**2/2+F(3,10**9)
after=F(2,100)*tail
post0=B*tail*root(tau*(1+R0)/2)
def evaluate(h):
    assert 0<=h<=min(edge,F(1,M))
    c=speed/(2*edge)
    strip=B*c*h**3/3
    miss=F(1,10**8)+dL
    shift=miss+strip+B**2*gate*(gp+h)
    assert shift<F(9,1000)
    def moment(n,k):
        return h*(M*h)**n*h**k*F(fac(k)*fac(n),fac(k+n+1))
    dark=miss*strip+B*c*sum(z*moment(n,2) for n,z in enumerate(coef))
    energy=c*root(sum(z*w*moment(i+j,4) for i,z in enumerate(coef) for j,w in enumerate(coef)))
    def weight(i):
        t=max(F(0),F(i,M)-h)/gp
        return 1/sum(t**k/fac(k) for k in range(9))
    lag=B**2*gate*sum((r+miss)*(x+shift)*weight(i) for i,(r,x) in enumerate(zip(rows,bright)))/M
    action=B**3/(3*speed)+B**2*edge/2-B*speed*edge**2/12+speed**2*edge**3/60
    action-=B**2*h-2*B*c*h**3/3+c**2*h**5/5
    assert action>0
    upper=(F(8441,10**9)+extra+after+lag+dark)**2*(1-sum((-action)**k/fac(k) for k in range(14)))+post0**2
    print('h, trillionths lag dark guard',h,*[int(x*10**12)+1 for x in (lag,dark,root(upper))])
    return upper,energy+dark+F(4,10)*(B*gate*root(gp/2+h)+B**2*gate*(gp+h))
flat,_=evaluate(F(0))
upper,port=evaluate(F(45,10000))
assert upper<F(65,10**7)**2
assert speed*edge<B
assert F(1,10**8)+F(4,10)**2+1<F(108,100)**2
err=F(2,10**9)+F(108,100)*dL+port
tv=(F(64,100)+err)*err
print('variation billionths',int(tv*10**9)+1)
assert F(77,1000)/(1-F(1,10**5))<F(78,1000)
assert F(78,1000)/(1-F(39,200))<F(32,100)**2
t=F(1,100)
E=1/sum(5**j*F(1,fac(j)) for j in range(40))
w=288*t**3*E
r=4*(12*t*t*E+2*w)
D=F(6698,100000)
# Sharp contrast enclosure from DS2813B.
cost=F(4,5)*(F(88,7)*F(31,36)*t*t/F(244,100)+r/2)
P=F(762,10000)
assert F(75356,10**6)+F(1,10**9)+2*cost<P
assert w<F(1,10**5)
a=F(54,1000)
assert F(4,5)*(F(671,10000)+r)<a
b=(1-w)*F(16,25)*(D-r)
n,m=43000,47000
L,R=F(4,5),F(35,100)
delta=F(67,100000)
a+=2*tv
P+=tv
b-=2*tv
assert 2*(F(67,1000)-tv)*(1-P)>F(12,100)
gap=2*a*F(16,100)+4*tv
cross=R/L*(gap*(2*a*L+F(13,1000))+2*tv*(2+4*gap))/m
V=P/n+(1+(R/L)**2)*(P-(b*L)**2)/m+cross
risk=(V+(R*delta)**2)/(b+delta)**2
print('after drift risk upper billionths',int(risk*10**9)+1)
assert risk<F(2028031,10**9)
assert F(22,7)<4*F(12,100)*(m-2)*F(13,1000)**2
print('width, gate and command caps',width,speed,B+speed*gamma,speed*(1+gamma/edge))
