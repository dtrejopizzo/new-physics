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
short=[[702324951, 193040091, 1415030469, 7764072827, 13499561564, 11621669221, 4715746978, -102614181, -860955957, 20047513, 728371294, 613140438, -193174501, -427545160, 279141207, 462695918, -271382146, -435477250, 252036031, 385025374, -220222159, -324434684, 177789908, 257351736, -127701654, -184994620, 71569208, 107669673, -10224230, -25689418, -55648583, -60161171], [-933341709, -7275818562, -11386294165, -5146684398, 4484539204, 8655346138, 7598972707, 4504920432, 1424772246, 70244074, 306791081, 307839999, -299447395, -327116920, 246758834, 282121828, -223866574, -252088187, 193783909, 219647871, -161528956, -184488348, 126741861, 146152968, -89161890, -104518821, 48649432, 59562205, -5130213, -11265997, -41475767, -40391665]]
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
def check(raw):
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
    assert min(m0[:2])>0 and det(m0)>0
    assert min(m0[:2])>F(1,1000) and det([x-e for x,e in zip(m0,[F(1,10000),F(1,10000),0])])>0 and max(g[0],g[1])+abs(g[2])<2
    W=[[sum(x*overlap(i,b) for i,x in enumerate(v)) for b in co] for v in U]
    m=[F(4,5)*(z+sum(x*y for x,y in zip(W[i],W[j]))/2) for z,(i,j) in zip(a,ij)]
    d=(W[0][0]*W[1][1]-W[0][1]*W[1][0])**2/det(g)
    one=(m[0]*g[1]+m[1]*g[0]-2*m[2]*g[2]-2*det(m))/det(g)+F(8,25)*d
    lo=min(g[:2])-abs(g[2])
    assert lo>1 and max(map(abs,g))<2 and max(map(abs,a))<2 and max(abs(x) for row in W for x in row)<2 and all(sum(map(abs,v))<100 for v in U)
    print(n,'ppm d2 one info',*[int(t*10**6) for t in (d,one,F(16,25)*d/one)],'gram',int(lo*1000),'peak2',int(sum(sum(map(abs,v))**2 for v in U)/lo)+1,'slew2',int(sum(sum(abs(x)*(4*i+6) for i,x in enumerate(v))**2 for v in B)/lo)+1)
    global gram,slack
    gram,slack=g,m0
    return d,one
d,one=check(raw)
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
D=F(isqrt(int((d-F(1,10**9))*10**16)),10**8)
b=(1-w)*F(16,25)*(D-r)
P=one+F(1,10**9)+2*cost
assert one-F(1,10**9)-2*cost-F(1,10**5)>F(66,1000)
assert F(4,5)*(D+F(1,10**6)+r)<F(51,1000)
assert d+F(1,10**9)<(D+F(1,10**6))**2
n,m=43000,47000
L,R=F(4,5),F(35,100)
a=F(51,1000)
delta=F(67,100000)
N=11800
W=2040
assert 2*F(314,100)*N/36-omega>W and 2*F(22,7)*N/36+omega<2080
B=[[F(x,10**10) for x in v] for v in raw]
curv=sum(8*(2*i+3)*(2*j+3)*(min(i,j)+1)*(min(i,j)+2)*(-1)**((i-j)//2)*x*y for v in B for i,x in enumerate(v) for j,y in enumerate(v) if (i-j)%2==0)
print("curvature",isqrt(int(curv))+1)
assert curv<800**2
assert 800+2*omega*(10+F(142,100)*omega)+F(142,100)*omega**2<1700
free=sum(upperroot(F(2*E[j]**2,3*(2*j+1)*W**(2*j+1))*(1+F(12*7*(2*j+1),36*W))) for j in range(3,len(E)))
feedback=7*(F(200,9*W**3)+1700*upperroot(F(400,21*W**7)))+F(2,10**9)
total=F(142,100)*F(9,10)*free+feedback
print('combined error upper trillionths',int(total*10**12)+1)
assert total<F(65,10**7)
assert P<F(69,1000) and w<F(1,10**5)
assert F(69,1000)/(1-w)<F(7,100) and F(7,100)/F(825,1000)<F(9,100)
assert F(314,100)*11/36>F(1,2) and F(314,100)/36-F(88,1000)**3/6>F(1,12)
tv=F(4,10**6)
assert (2*F(3,10)+total)*total<tv
b-=2*tv
P+=tv
a+=2*tv
assert 2*F(659,10000)*(1-P)>F(12,100) and F(22,7)<4*F(12,100)*(m-2)*F(13,1000)**2
assert 2*F(66,1000)*(1-P)>F(12,100)
gap=2*a*F(16,100)+4*tv
cross=R/L*(gap*(2*a*L+F(13,1000))+2*tv*(2+4*gap))/m
V=P/n+(1+(R/L)**2)*(P-(b*L)**2)/m+cross
risk=(V+(R*delta)**2)/(b+delta)**2
print('finite risk upper billionths',int(risk*10**9)+1)
assert risk<F(2028031,10**9)

def possible(t):
    z=[x-t*y for x,y in zip(slack,gram)]
    return z[0]>0 and det(z)>0
lo,hi=F(0),F(50)
for _ in range(60):
    mid=(lo+hi)/2
    if possible(mid):lo=mid
    else:hi=mid
eta=F(4,5);B2=F(49,4);alpha=F(147,16);c=B2/2
lam=alpha+c
den=2*alpha*B2
assert possible(lo) and not possible(hi)
assert eta*(lam**2+F(5,16)*B2**2)==den
assert alpha*36>300
tau=1-F(1,10**10)
assert 2*fac(6)/F(600)**6<1-tau
assert (1+omega/W)**2+(lam/W)**2<F(102,100)
tail=sum(upperroot(F(2*E[j]**2,3*(2*j-1)*W**(2*j-1))*(1+F(12*7*(2*j-1),36*W))) for j in range(3,len(E)))
lower=1-eta*(hi+F(102,100)*tail**2)/den
upper=(1-eta*lo/den)/tau
print('tail nanounits, threshold lower and upper trillionths',int(tail*10**9)+1,int(lower*10**12),int(upper*10**12)+1)
lost=alpha*36/(9*N)
K=1+c*(4/alpha+65*lost)
assert 2*800**2+2*(2*omega*(10+F(142,100)*omega)+F(142,100)*omega**2)**2<1700**2
dual=K*upperroot(eta)*((alpha**2+lam**2)/2+1700)/(den*tau)
gap=(lower-upperroot(eta*upper))/dual
print('dual upper millionths, gap lower billionths',int(dual*10**6)+1,int(gap*10**9))
assert lower>F(999994,10**6) and upper<F(999995,10**6)
assert gap>F(2912,10**6)
assert gap-total>F(29055,10**7)
