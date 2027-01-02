from fractions import Fraction as F
from math import factorial as fac,comb
S=10**22
p=F('3.1415926535897932384626433832795028841971')
def coefficients(j):
    t=[F(int(10**35*(-1)**k*(p*j/2)**(2*k)/fac(2*k)),10**35) for k in range(85)]
    m=[sum(a*F(2,2*k+i+1) for k,a in enumerate(t)) if i%2==0 else 0 for i in range(71)]
    m=[F(int(x*10**30),10**30) for x in m]
    return [int(S*p**n/fac(n)*sum(comb(n,i)*F(21,20)**(n-i)*m[i] for i in range(n+1))) for n in range(71)]
def df(n):
    return 1 if n<2 else n*df(n-2)
def overlap(n,c):
    return sum(F(c[k]*fac(k)*(-1)**((k-n)//2),S*df(k-n)*df(k+n+1)) for k in range(n,71,2))
def G(i,j):return F(int(i==j),2*i+1)
def A(i,j):
    if (i-j)%2==0:return G(i,j)/2
    return F([0,-1,0,1][(i-j)%4],i*(i+1)-j*(j+1))/p

u,v,w=map(coefficients,(1,3,9))
co=[[F(7*x+24*y,25) for x,y in zip(u,w)],v]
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
    g=compress(G);a=compress(A)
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
    W=[[sum(x*overlap(i,b) for i,x in enumerate(v)) for b in co] for v in U]
    m=[F(16,25)*(z+sum(x*y for x,y in zip(W[i],W[j]))/2) for z,(i,j) in zip(a,ij)]
    d=(W[0][0]*W[1][1]-W[0][1]*W[1][0])**2/det(g)
    one=(m[0]*g[1]+m[1]*g[0]-2*m[2]*g[2]-2*det(m))/det(g)+F(128,625)*d
    e=F(64,625)*d
    f=det(m)/det(g)-e
    assert e+F(1,10**9)<F(1)*(det(m)/det(g)-f*(one+2*f)+f*f-F(1,10**9))
    lo=min(g[:2])-abs(g[2])
    assert lo>1 and max(map(abs,g))<2 and max(map(abs,a))<2 and max(abs(x) for row in W for x in row)<2 and all(sum(map(abs,v))<100 for v in U)
    return d,one

d,one=check(raw,True)
assert 8*F(7**71,fac(71))+4*3**7*(F(15**170,fac(170))+F(85,10**35)+F(5,10**39))+2*3**7*F(1,10**30)+F(71,10**22)+F(30*3**7,10**39)<F(1,10**19)
t=F(1,100)
E=1/sum(5**j*F(1,fac(j)) for j in range(40))
w=288*t**3*E
r=4*(12*t*t*E+2*w)
from math import isqrt
U=[[F(x+y,10**10) for x,y in zip(v+[0,0],[0,0]+v)] for v in raw]
def end(j):
    return sum(sum((-1)**(i//2)*fac(i+j)*v[i]/(fac(j)*fac(i-j)) for i in range(j,len(v)) if i%2==k)**2 for k in [0,1] for v in U)
assert end(0)==end(1)==0
E=[isqrt(int(end(j)))+1 for j in range(len(U[0]))]
assert end(2)==0
def upperroot(t):
    return F(isqrt(int(t*10**30))+1,10**15)
a0=upperroot(sum(v[0]**2 for v in U))
a1=upperroot(sum(v[1]**2 for v in U))/6
cost=F(4,5)*(F(88,7)*F(31,36)*t*t*2*a0*a1+2*F(44,7)**3*t**4*F(2,5)+r/2)/2
n,m=43000,47000
L,R=F(4,5),F(35,100)
delta=F(67,100000)
N=11800
W=2040
assert 2*F(314,100)*N/36-omega>W and 2*F(22,7)*N/36+omega<2080
B=[[F(x,10**10) for x in v] for v in raw]
curv=sum(8*(2*i+3)*(2*j+3)*(min(i,j)+1)*(min(i,j)+2)*(-1)**((i-j)//2)*x*y for v in B for i,x in enumerate(v) for j,y in enumerate(v) if (i-j)%2==0)
print("curvature",isqrt(int(curv))+1)
assert curv<772**2
assert 772+2*omega*(10+F(156,100)*omega)+F(156,100)*omega**2<1700
free=sum(upperroot(F(2*E[j]**2,3*(2*j+1)*W**(2*j+1))*(1+F(12*7*(2*j+1),36*W))) for j in range(3,len(E)))
feedback=7*(F(200,9*W**3)+1700*upperroot(F(400,21*W**7)))+F(2,10**9)
total=F(142,100)*F(9,10)*free+feedback
print('combined error upper trillionths',int(total*10**12)+1)

tv=F(4,10**6)

assert F(314,100)*11/36>F(1,2) and F(314,100)/36-F(88,1000)**3/6>F(1,12)
# Raw target efficiency .64 in the chosen metric.
eta=F(16,25)
B2=F(49,4)
den=2*F(147,16)*B2
assert F(4,5)*(F(147,16)+B2/2)**2/den>F(83,100)
def compare(d,one):
    f=eta**2*d/one
    print('midpoint ideal information millionths',int(f*10**6))
    assert one>F(53,1000) and d<F(5,1000)
    assert eta**2*(d+F(1,10**9))/(one-F(1,10**9))-f<F(1,10**7)
    assert f-eta**2*(d-F(1,10**9))/(one+F(1,10**9))<F(1,10**7)
    mass=one+F(1,10**9)+2*cost
    small=one-F(1,10**9)-2*cost-F(1,10**5)-tv
    assert mass<F(62,1000) and w<F(1,10**5)
    assert mass/(1-w)<F(7,100) and F(7,100)/F(825,1000)<F(9,100)
    # 2810 pilot correction
    P=mass+tv
    a=eta*upperroot(d+F(1,10**9))+F(4,5)*r+2*tv
    b=(1-w)*(F(64,125)*(upperroot(d-F(1,10**9))-F(1,10**15))-F(16,25)*r)-2*tv
    assert 0<b and a+2*tv<small and 2*small*(1-P)>F(99,1000)
    atom=F(14,1000)
    assert F(22,7)<4*F(99,1000)*(m-2)*atom**2
    gap=2*a*F(16,100)+4*tv
    cross=R/L*(gap*(2*a*L+atom)+2*tv*(2+4*gap))/m
    assert P<F(".060504") and b>F(".03513") and gap<F(".0141") and 2*a*L<F(".071") and b*L>gap/2
    assert small>F(".060400") and a<F(".04413") and a*L<F(".0353")
    V=P/n+(1+(R/L)**2)*(P-(b*L)**2)/m+cross
    risk=(V+(R*delta)**2)/(b+delta)**2
    print('risk upper billionths',int(risk*10**9)+1)
    return f,risk
assert total<F(65,10**7) and (F(6,10)+total)*total<tv
f,risk=compare(d,one)
assert risk<F(2330558,10**9)
lower=(eta*(upperroot(d-F(1,10**9))-F(1,10**15))-2*tv)**2/(one+F(1,10**9)+tv)
print('midpoint signed lower billionths',int(lower*10**9))
assert lower>F(302629,10**7)*F(105,100)
from fractions import Fraction as F
from math import comb
from functools import lru_cache
class I:
 def __init__(s,l,r=None):
  s.l,s.r=(l.l,l.r) if isinstance(l,I) else (F(l),F(l if r is None else r))
 def __add__(s,t):
  t=I(t);return I(s.l+t.l,s.r+t.r)
 __radd__=__add__
 def __mul__(s,t):
  t=I(t);a=[x*y for x in (s.l,s.r) for y in (t.l,t.r)]
  return I(min(a),max(a))
 __rmul__=__mul__
 def mag(s):return max(abs(s.l),abs(s.r))
def sym(x):return I(-x,x)
n,m=43000,47000
P,Q,b,L,q=map(F,['.060504','.060400','.03513','.8','.46'])
var=P-(b*L)**2
adj=var-2*q*b*L*(1-P)+q*q*P*(1-P)
VN=10**6*(P/n+adj/m)
VW=10**6*var/(m*L*L)
low=10**6*(Q-F('.0353')**2-F('.0071')**2)/(m*L*L)
C=10**6*(F('.0141')*(F('.071')+q)+F('.000008')*(1+q))/(2*m*L)
# one pilot centered summand, both coordinates
M=F('.034')
V=F('.00005')
K={2:V}
for j in range(3,9):
 K[j]=V*M**(j-2)+sum(comb(j-1,l-1)*K[l]*V*M**(j-l-2) for l in range(2,j-1))
def cumul(i,j):
 if i+j>2:return sym(m*K[i+j])
 return [I(low,VW),sym(C),I(0,VN)][i]
@lru_cache(None)
def moment(i,j):
 if i+j<2:return I(int(i+j==0))
 return sum((comb(i-int(i>0),s-int(i>0))*comb(j-int(i==0),t-int(i==0))*cumul(s,t)*moment(i-s,j-t)
             for s in range(int(i>0),i+1) for t in range(int(i==0),j+1) if s+t>=2),I(0))
def prod(A,B,i):
 return sum(x*y*moment(i,j+l) for j,x in enumerate(A) for l,y in enumerate(B))
def bound(t):
 a,h,j,k=map(F,['28.02','-.135','-.0895','.005'])
 G=[a+t*(h+t*(j+t*k)),h+t*(2*j+3*k*t),j+3*k*t,k]
 B=b+t*F(1,1000)
 H=[B*x for x in G]
 H[0]=H[0]+(-1)
 main=prod(G,G,2).r+700*prod(G,H,1).mag()+350**2*prod(H,H,0).r
 return F('1.002')*main+501*F('.00184')**2*prod(G,G,0).r
assert 1000*(1+q+F('.071')+q*P)/m<M
assert 1000*(1+F('.071'))/(m*L)<M
assert max(P*(1+q*q),P/(L*L))*10**6/m**2<V
def cover(l,r):
 global count
 count+=1
 u=bound(I(l,r))
 if u<1996 and r-l<=F(1,32):return u
 assert r-l>F(1,10000),(l,r,int(u))
 mid=(l+r)/2
 return max(cover(l,mid),cover(mid,r))
count=0
for j in range(9):
 print(j,int(cover(F(j),F(j+1))*1000)+1)
print('nodes',count)
assert count==567
def estimate(total,plus,minus,plus_hits,minus_hits):
 # Raw signed sums, minus group not negated. Hits count nonzero outcomes.
 A=F(plus+minus,m)-q*F(plus_hits-minus_hits,m)
 S=F(plus-minus,m)/L
 t=1000*(S-b)
 gain=F('28.02')+t*(F('-.135')+t*(F('-.0895')+F('.005')*t))
 return max(-F('.35'),min(F('.35'),gain*(F(total,n)-A)))
assert estimate(0,650,-650,1410,1410)==0
assert estimate(350,650,-650,1410,1400)==-estimate(-350,650,-650,1400,1410)
assert estimate(n,650,-650,1410,1410)==F('.35')
