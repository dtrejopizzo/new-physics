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
raw=[[289921, -4901555, -10045167, 11684, 18579797, 19107352, -1186964, -12212768, 439343, 11976374, 2409833, -10076591, -4073710, 7901752, 4969220, -5516837, -5077199, 3092698, 4363553, -847051, -2739259, -801589], [1127601, 5361905, 9942583, 9185930, 3853316, 888828, 2310828, 2664362, -413759, -2056505, 281017, 1993945, 33483, -1758888, -265419, 1440268, 416815, -1046480, -460559, 598092, 353611, -144775]]
ij=[(0,0),(1,1),(0,1)]
def det(m):return m[0]*m[1]-m[2]**2
def check(raw):
    n=len(raw[0])
    B=[[F(t,10**7) for t in v] for v in raw]
    U=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in B]
    def compress(f):
        return [sum(x*y*f(i,j) for i,x in enumerate(U[k]) for j,y in enumerate(U[l])) for k,l in ij]
    g=compress(G);a=compress(A)
    W=[[sum(x*overlap(i,b) for i,x in enumerate(v)) for b in co] for v in U]
    m=[F(4,5)*(z+sum(x*y for x,y in zip(W[i],W[j]))/2) for z,(i,j) in zip(a,ij)]
    d=(W[0][0]*W[1][1]-W[0][1]*W[1][0])**2/det(g)
    one=(m[0]*g[1]+m[1]*g[0]-2*m[2]*g[2]-2*det(m))/det(g)+F(8,25)*d
    lo=min(g[:2])-abs(g[2])
    assert lo>F(999,1000) and max(map(abs,g))<2 and max(map(abs,a))<2 and max(abs(x) for row in W for x in row)<2 and all(sum(map(abs,v))<100 for v in U)
    print(n,'ppm d2 one info',*[int(t*10**6) for t in (d,one,F(16,25)*d/one)],'gram',int(lo*1000),'peak2',int(sum(sum(map(abs,v))**2 for v in U)/lo)+1,'slew2',int(sum(sum(abs(x)*(4*i+6) for i,x in enumerate(v))**2 for v in B)/lo)+1)
    return d,one
d,one=check(raw)
def hull(raw,depth):
    m=len(raw[0])+1
    cols=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in raw]
    def coeff(v,r,k):
        return sum(v[n]*(-1)**((r-n)//2+n+j)*comb(n,j)**2*comb(m-n,k-j) for n in range(r,m+1,2) for j in range(max(0,k+n-m),min(n,k)+1))
    points=[tuple(F(coeff(v,r,k),10**7*comb(m,k)) for v in cols for r in range(2)) for k in range(m+1)]
    def split(P,l):
        if not l:
            return max(sum(x*x for x in row) for row in P),(m*2**depth)**2*max(sum((x-y)**2 for x,y in zip(u,v)) for u,v in zip(P,P[1:]))
        L=[];R=[]
        while P:
            L.append(P[0]);R.append(P[-1])
            P=[tuple((x+y)/2 for x,y in zip(u,v)) for u,v in zip(P,P[1:])]
        return tuple(map(max,zip(split(L,l-1),split(R[::-1],l-1))))
    return [int(z*1000/999)+1 for z in split(points,depth)]
print('hull bounds',hull(raw,4))
def moment(n):return F(1,n+1) if n%2==0 else F(0)
def form(a,b):
    g=h=0
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            c=F(u*v,S*S)
            g+=c*moment(i+j)*[1,0,-1,0][(i-j)%4]
            if i>j:
                q=sum(moment(i-1-k)*moment(j+k) for k in range(i-j))
            else:
                q=-sum(moment(j-1-k)*moment(i+k) for k in range(j-i))
            h+=c*q*[0,-1,0,1][(i-j)%4]/(2*p)
    return g,h+g/2
gram,sea=zip(*(form(co[i],co[j]) for i,j in ij))
def determinant(m):return m[0]*m[1]-m[2]**2
d2=determinant(gram)
a,b,c=gram
M=[F(4,5)*(x+y/2) for x,y in zip(sea,(a*a+c*c,b*b+c*c,c*(a+b)))]
den=(M[0]*b+M[1]*a-2*c*M[2]-2*determinant(M))/d2
den+=F(8,25)*d2
I=F(16,25)*d2/den
print('gram,sea,one,I ppm',[int(x*10**6) for x in (*gram,*sea,den,I)])
print('d2 ppm',int(10**6*d2))
assert 7**2+24**2==25**2
assert 8*F(7**71,fac(71))+4*3**7*(F(15**170,fac(170))+F(85,10**35)+F(5,10**39))+2*3**7*F(1,10**30)+F(71,10**22)+F(30*3**7,10**39)<F(1,10**19)
assert F(5728,10**6)<d<F(5729,10**6) and F(78118,10**6)<one<F(78119,10**6)
assert F(12338,10**6)<d2<F(12339,10**6) and F(363488,10**6)<den<F(363489,10**6)
assert F(46928,10**6)<F(16,25)*d/one<F(46929,10**6) and F(21724,10**6)<I<F(21725,10**6)
assert hull(raw,4)[0]==3 and hull(raw,4)[1]<=389*256
assert 4*389*256<640**2 and 4*3<F(35,10)**2
both=determinant(M)/d2-F(4,25)*d2
assert both>F(13611,10**6) and 1-den-both>F(62281,10**5)
L=F(4,5)
radius=F(35,100)
for n in (100,85):
    t=F(1,n)
    E=1/sum((n*F(1,20))**j/fac(j) for j in range(40))
    w=288*t**3*E
    r=4*(12*t*t*E+2*w)
    angle=F(3,2)*r/(F(111,1000)-r)
    cost=F(4,5)*(F(88,7)*t*t/F(244,100)+r/2)
    m=cost+4*angle
    assert m<F(1361,100000)
    k=(L*(F(1111,10000)+r))**2/4
    I0=4*k/(F(36348,100000)-m)
    kappa=k/(k+(F(1361,100000)-m)*(F(6228,10000)-m))
    lower=1/(16000*I0/(1-kappa*(L*L+L*radius/2)**2)+(F(22,7)/radius)**2)
    slope=(1-w)*L*L*(F(7567,100000)-r)
    upper=(F(78120,10**6)+cost)/slope**2*(F(1,44000)+(1+radius/L+(radius/L)**2)/56000)
    print(n,'upper ceil, lower floor in billionths',int(upper*10**9)+1,int(lower*10**9),'ratio floor',int(1000*lower/upper),'per mille')
    assert upper<lower
    if n==100:
        assert upper*F(10,9)<F(1931,10**6) and lower>F(2044,10**6)
        print('with 10000 off attempts upper billionths',int(upper*10**10/9)+1)
