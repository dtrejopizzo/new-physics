from fractions import Fraction as F
from math import factorial as fac,comb
def G(i,j):return F(int(i==j),2*i+1)

omega=F("11.8")
short=[[1034767914, 5216123511, 9738994753, 9755419231, 5998132677, 2579136886, 977359315, 437037248, 399938235, 343658127, -55695253, -257578284, 63429570, 243991124, -59181032, -218631812, 52781968, 187337078, -43568872, -151615812, 32499743, 112128269, -20026998, -68949097, 6245781, 22080262, 9053105, 28197133], [-4612245, 5096083155, 7940757033, -1464434141, -13500971945, -14243173377, -6631154153, -515870089, 1487190523, 833188319, -846208580, -986855033, 638289036, 937246061, -595193445, -869131773, 531888618, 761349411, -445129087, -627138168, 338359741, 474659426, -214659940, -307286980, 76283125, 126622813, 75141697, 65656616]]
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
ij=[(0,0),(1,1),(0,1)]
def det(m):return m[0]*m[1]-m[2]**2
def check(raw,adjust):
    n=len(raw[0])
    B=[[F(t,10**10) for t in v] for v in raw]
    U=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in B]
    def compress(f):
        return [sum(x*y*f(i,j) for i,x in enumerate(U[k]) for j,y in enumerate(U[l])) for k,l in ij]
    g=compress(G)
    m0=[]
    for i,k in ij:
        D0=sum(4*(2*j+3)*x*y for j,(x,y) in enumerate(zip(B[i],B[k])))
        C0=-2*sum(x*y for x,y in zip(B[i],U[k][1:]))
        m0.append((F(5,16)*F(7,2)**4-omega**2)*g[len(m0)]-2*omega*C0-D0)
    global trD
    assert min(g[:2])-abs(g[2])>F(1,10) and F(2)*fac(8)/600**8<F(1,10**12)
    trD=(F(5,16)*F(7,2)**4*sum(g[:2])-sum(m0[:2]))
    assert trD<100 and sum(g[:2])<F(156,100)**2 and max(g[:2])+abs(g[2])<2
    if adjust:
        factor=F(4,5)/(2*F(147,16)*F(49,4))
        g=[x*(1+F(1,10**9))-factor*y for x,y in zip(g,m0)]
    return g
from math import isqrt
M=160
K=16
Q=2**24
H=2**90
J=len(raw[0])+2
S=H*M**(J-1)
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
U=[[F(x+y,10**10) for x,y in zip(v+[0,0],[0,0]+v)] for v in raw]
a,b,c=check(raw,True)
assert min(a,b)-abs(c)>1
assert a>0 and a*b>c*c
U[1]=[y-c*x/a for x,y in zip(*U)]
def weights(v,r):
    return [(-1 if x<0 else 1)*isqrt(int(F(16,245)*x*x*H*H/r)) for x in v]
# i^j P_j(2t-1), expansion in (1-t)
def poly(v):
    return [add(*(scale([(1,0),(0,1),(-1,0),(0,-1)][j%4],(-1)**k*comb(j,k)*comb(j+k,k)*v[j]) for j in range(k,J))) for k in range(J)]
base=[poly(weights(v,r)) for v,r in zip(U,[a,b-c*c/a])]
def local(h):
    return [[add(*(scale(base[i][k],comb(k,j)*h**(k-j)*M**(J-1-k)) for k in range(j,J))) for i in I] for j in range(J)]+[[O,O] for _ in range(K+3)]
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
peak=slew=err=total=0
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
    for n in range(max(2*K+2,J+K)):
        row=[]
        for i in I:
            for l in I:
                val=scale(X[n+1][2*i+l],-M*(n+1)*Q) if n<=K else O
                row.append(add(val,*(mul(q[n-j][i],star(D[j][l])) for j in range(K+1) if 0<=n-j<J)))
            val=scale(rhs(q,n,i),Q) if n<J else O
            row.append(add(val,*(neg(mul(X[n-j][2*i+l],D[j][l])) for j in range(K+1) if 0<=n-j<len(X) for l in I)))
        e+=up(row)
    err=max(err,e)
    total+=e
assert d0==d1==[O,O]
print(M,K,peak//Q+1,slew//Q+1,err*10**12//(S*Q)+1)
print(J,total*10**9//(S*Q*M)+1)
def bern(row):
    k=len(row)-1
    return max(sum(a*a for i in I for l in I for a in [sum(F(comb(j,r),comb(k,r))*row[r][i][l] for r in range(j+1))]) for j in range(k+1))
bp=bs=0
for _,_,D in data:
    bp=max(bp,bern(D))
    bs=max(bs,bern([[scale(x,j*M) for x in r] for j,r in enumerate(D)][1:]))
print('Bernstein peak and slew below',isqrt(int(bp))//Q+1,isqrt(int(bs))//Q+1)
assert all(abs(y)<2**31 for _,_,D in data for pair in D for z in pair for y in z)
assert bp<20**2*Q**2 and bs<3031**2*Q**2
assert all(x%8==0 for col in base for z in col for x in scale(z,M**(J-1)))
match=F(2*J,H)
res=F(total,S*Q*M)+F(11,2)*match
assert res<F(47,10**6)
def deriv_bern(D):
 k=K-1
 from math import lcm
 den=lcm(*(comb(k,r) for r in range(k+1)))
 return F(sum(up([add(*(scale(D[r+1][i],(r+1)*comb(j,r)*(den//comb(k,r))) for r in range(j+1))) for i in I]) for j in range(k+1)),den*(k+1)*Q)
area=sum(deriv_bern(D) for _,_,D in data)
print('variation upper thousandths',int(1000*area)+1)
assert area<F('137.531')
timer=F('0.0000005')
hs=res+F('1.265')*(2*timer*area+F(30,10**6)+F('1.5')*F(50,10**6))
assert hs<F('.000365')
print('combined post-loss error billionths upper',int(hs*10**9)+1)
def diff(D):
 return [[scale(x,-j*M) for x in row] for j,row in enumerate(D) if j]
def command(D,pole):
 return [[add(scale(x,pole),y) for x,y in zip(d,v)] for d,v in zip(D,diff(D)+[[O,O]])]
def vertices(poly):
 k=len(poly)-1
 return [tuple(sum(F(comb(j,r)*poly[r][i][l],comb(k,r)) for r in range(j+1)) for i in I for l in I) for j in range(k+1)]
def sqn(v):return sum(x*x for x in v)
def fits(p,cap,depth=0):
 if max(map(sqn,p))<=cap:return True
 if max(sqn(p[0]),sqn(p[-1]))>cap:return False
 assert depth<18
 left=[];right=[]
 while p:
  left.append(p[0]);right.append(p[-1])
  p=[tuple((a+b)/2 for a,b in zip(u,v)) for u,v in zip(p,p[1:])]
 return fits(left,cap,depth+1) and fits(right[::-1],cap,depth+1)
pole=500
weights=[0, 1001420, -6289393, 7538166, 2417825, -4609848, -2748002, 2689831, 0, 1]
weights[-1]-=sum(weights)
axis=[10,-5,-6,-15]
def root(x):return F(isqrt(int(x*10**30))+1,10**15)
def trim(p):
 l=[];r=[]
 while p:
  l.append(p[0]);r.append(p[-1])
  p=[tuple((x+y)/2 for x,y in zip(a,b)) for a,b in zip(p,p[1:])]
 return l,r[::-1]
def parts(p):
 for _ in range(2):
  p=[u for v in p for u in trim(v)]
 return p
def vs(D):return [tuple(x/F(Q*pole) for x in row) for row in vertices(D)]
def derivative(v,m):
 return [tuple(m*(len(v)-1)*(y-x) for x,y in zip(a,b)) for a,b in zip(v,v[1:])]
for _,_,D in data[:-2]:
 v=vs(command(D,pole))
 assert fits(v,31**2) and fits(derivative(v,M),3515**2)
zero=(F(0),)*4
table=[[zero]*(K+1) for _ in range(4)]
for _,_,D in data[-2:][::-1]:
 table+=parts([vs(command(D,pole))[::-1]])
drive=[[zero]*(K+1) for _ in range(4)]
for _,_,D in data[-2:][::-1]:
 drive+=parts([vs([[scale(x,pole) for x in row] for row in D])[::-1]])
weighted=F(0)
f=F(0)
l1=l2=variation=F(0)
rate=640
samples=[]
for i,v in enumerate(table):
 A,B,C=[F(weights[i-j],10**7) if 0<=i-j<len(weights) else F(0) for j in range(3)]
 a,b,c=(B+C)/2,B-C,(A-2*B+C)/2
 assert max(abs(a),abs(a+b/2),abs(a+b+c))<1
 def u(j):
  return a+rate*b/pole+(b+2*rate*c/pole)*j/K+c*j*(j-1)/(K*(K-1))
 y=[tuple(x+u(j)*r/20 for x,r in zip(row,axis)) for j,row in enumerate(v)]
 samples.append((y,rate))
 assert fits(y,31**2)
 assert fits(derivative(y,rate),3515**2),i
 P=[f,a/rate,b/(2*rate),c/(3*rate)]
 f=sum(P)
 l2+=sum(x*z/(i+j+1) for i,x in enumerate(P) for j,z in enumerate(P))/rate
 cell=sum(abs(sum(F(comb(j,k),comb(3,k))*P[k] for k in range(j+1))) for j in range(4))/(4*rate)
 l1+=cell
 off=max(root(sqn(v)-sum(x*y for x,y in zip(v,axis))**2/sqn(axis)) for v in drive[i])
 weighted+=cell*(F(49,8)+2*off+1)
 variation+=max(abs(b),abs(b+2*c))
assert f==0
assert sqn(axis)<400
alpha=F(1,10**6)
beta=F(1,10000)
mean=sum(root(sqn(v)) for _,_,D in data for v in vertices(D))/(M*(K+1)*Q)+F(3,M)
print("mean upper thousandths",int(mean*1000)+1)
act=mean*alpha+(1+alpha)*beta*(area+variation)/pole
correction=F('1.265')*weighted+F('.895')*F('3.5')*root(l2)
budget=res+F(80,10**6)+correction+F('1.265')*(act+F(25,10**6))
for name,x in [('L1',l1),('L2',root(l2)),('weighted',weighted),('correction',correction),('budget',budget)]:
 print(name,'upper trillionths',int(x*10**12)+1)
assert budget<F('.000354')
assert F('.895')**2>F('.8') and F('1.265')**2>F('1.6')
assert len(weights)==10 and sum(weights)==0
assert max(abs(x) for _,_,D in data for row in command(D,pole) for z in row for x in z)<2**41
print('correction weights in ten-millionths',*weights)
print('h j Re_u1 Im_u1 Re_u2 Im_u2')
for h,(_,_,D) in enumerate(data):
 for j,(x,y) in enumerate(command(D,pole)):
  print(h,j,*x,*y)
samples.extend((vs(command(D,pole))[::-1],M) for _,_,D in data[:-2][::-1])
tv=[]; skew=F(1,10**7)
slopes=[zero]
polys=[]
def cubic(v,m):
 a,b=derivative(v,1)[::K-1]
 w=[v[0],tuple(x+t/3 for x,t in zip(v[0],a)),tuple(x-t/3 for x,t in zip(v[-1],b)),v[-1]]
 w=[tuple(F(round(x*2**24),2**24) for x in z) for z in w]
 assert fits(w,F("30.999")**2) and fits(derivative(w,m),3515**2)
 assert fits(derivative(w,m),(3515*(1-2*m*skew))**2)
 tv.append(sum(root(sqn(t)) for t in derivative(w,1))/3)
 slopes.extend(derivative(w,m))
 polys.append(w)
 err=0
 for j,z in enumerate(v):
  e=tuple(x-sum(comb(3,i)*comb(K-3,j-i)*y[l] for i,y in enumerate(w) if i<=j)/F(comb(K,j)) for l,x in enumerate(z))
  err+=root(sqn(e))
 return err/((K+1)*m)
for r in [640]:
 cost=0
 count=0
 last=zero
 for v,m in samples:
  assert last==v[0]
  last=v[-1]
  cells=[v]
  while m<r:
   cells=[z for p in cells for z in trim(p)]
   m*=2
  count+=len(cells)
  cost+=sum(cubic(p,m) for p in cells)
 assert last==zero
 bound=budget+F('1.265')*(1+alpha)*cost
 print('grid count error total trillionths',r,count,int(cost*10**12)+1,int(bound*10**12)+1,flush=True)
 if bound<F('.000365'):break
assert bound<F('.000365')
assert len(tv)==644
slopes.append(zero)
V=sum(root(sqn(tuple(x-y for x,y in zip(a,b)))) for a,b in zip(slopes,slopes[1:]))
print('derivative variation upper',int(V)+1)
def tents(L):
 # exact integral weights piecewise affine times power
 out={}
 for i,v in enumerate(polys[:22]):
  for j in range(L):
   for side in (0,1):
    def weight(r):
     return sum(F(comb(r,l)*j**(r-l),640*L**(r+1)*(l+2)*(1 if side else l+1)) for l in range(r+1))
    A,B,C,D=map(weight,range(4))
    def integrate(a,b,c,d):
     return A*a+3*B*(b-a)+3*C*(a-2*b+c)+D*(d-3*c+3*b-a)
    n=i*L+j+side
    out[n]=tuple(x+integrate(*y) for x,y in zip(out.get(n,zero),zip(*v)))
 return out
L,k,n=2,32,-24
out=tents(L)
assert n+2*k<22*L and len(polys)==644
h0=F(1,640*L)
penalty=1+2*F('1.0001')/(500*h0)
v=[sum((-1)**j*comb(2*k,j)*out.get(n+j,zero)[i] for j in range(2*k+1))/comb(2*k,k) for i in range(4)]
z=root(sqn(v))-F(1,10**15)
x=2700*h0/2
assert 0<x<F('1.57')
s=x-x**3/6+x**5/120
bank=31*h0*(2*s)**(2*k)/comb(2*k,k)
floor=F('.999999')*(z-bank)/penalty
print('trillionths target lower, bank upper, delivered lower',int(z*10**12),int(bank*10**12)+1,int(floor*10**12))
assert floor>F('.000016')
assert F(2700,47)/(2*F(22,7))>9
