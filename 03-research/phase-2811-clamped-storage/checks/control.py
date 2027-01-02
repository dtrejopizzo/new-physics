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
omega=F("11.75")
short=[[721554581, 278033658, 1505311826, 7806048638, 13528356669, 11555425122, 4481871262, -232421782, -646910866, 247376596, 596323342, 406213986, -94587531, -260126240, 197897446, 331203362, -220873685, -350516473, 237154434, 351620588, -245031138, -350601766], [-920798367, -7307151283, -11495685793, -5080467824, 4858464218, 8893809838, 7366362762, 4193424813, 1436172990, 163112688, 191572408, 187027335, -218545863, -232027065, 189778092, 213864781, -192379522, -212518794, 191152181, 212051306, -190464660, -209506236]]
raw=[]
for x in short:
    y=x[:]
    for k in (0,1):
        i=len(y)
        y.append(-sum(F((-1)**((i-j)//2)*(2*j+3)*x[j],2*i+3) for j in range(k,len(x),2)))
    assert all(sum((-1)**(j//2)*(2*j+3)*y[j] for j in range(k,len(y),2))==0 for k in (0,1))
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
    return d,one
d,one=check(raw)
assert 8*F(7**71,fac(71))+4*3**7*(F(15**170,fac(170))+F(85,10**35)+F(5,10**39))+2*3**7*F(1,10**30)+F(71,10**22)+F(30*3**7,10**39)<F(1,10**19)
t=F(1,100)
E=1/sum(5**j*F(1,fac(j)) for j in range(40))
w=288*t**3*E
r=4*(12*t*t*E+2*w)
cost=F(4,5)*(F(88,7)*F(31,36)*t*t/F(244,100)+r/2)
from math import isqrt
U=[[F(x+y,10**10) for x,y in zip(v+[0,0],[0,0]+v)] for v in raw]
def end(j):
    return sum(sum((-1)**(i//2)*fac(i+j)*v[i]/(fac(j)*fac(i-j)) for i in range(j,len(v)) if i%2==k)**2 for k in [0,1] for v in U)
assert end(0)==end(1)==0
E=[isqrt(int(end(j)))+1 for j in range(len(U[0]))]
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
N=24500
W=4260
assert 2*F(314,100)*N/36-omega>W and 2*F(22,7)*N/36+omega<4290
def upperroot(t):
    return F(isqrt(int(t*10**30))+1,10**15)
free=sum(upperroot(F(4*E[j]**2,3*(2*j+1)*W**(2*j+1))) for j in range(2,len(E)))
feedback=70*upperroot(F(400,15*W**5))+F(2,10**9)
total=F(142,100)*F(9,10)*free+feedback
print('combined error upper trillionths',int(total*10**12)+1)
assert total<F(6,10**6)
tv=F(24,10**6)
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
