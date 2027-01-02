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
    assert points[0]==points[1]==points[-1]==points[-2]==(0,0,0,0)
    eta=F(4,5)
    f=eta/(1-eta)*F(1000,999)
    c=F(49,8)
    def sq(row):return sum(x*x for x in row)
    maxima=[F(0)]*3
    def split(P,l):
        if not l:
            top=max(map(sq,P))*f
            assert top<2*c
            deriv=[[m*2**depth*(y-x) for x,y in zip(u,v)] for u,v in zip(P,P[1:])]
            second=[[2**depth*(m-1)*(y-x) for x,y in zip(a,b)] for a,b in zip(deriv,deriv[1:])]
            for index,rows in enumerate((P,deriv,second)):
                maxima[index]=max(maxima[index],f*max(map(sq,rows)))
            vals=[]
            for i,row in enumerate(P):
                vals.append(sq([F(i,m)*x+F(m-i,m)*y-c*z for x,y,z in zip(deriv[i-1],deriv[min(i,m-1)],row)]))
            from math import isqrt
            def root(x):return F(isqrt(int(x*10**8))+1,10000)
            B=2*c
            g2=max(vals)*f
            peak=g2/(B-top)
            Y=root(max(map(sq,second))*f)+c*root(max(map(sq,deriv))*f)+top*root(g2)/2
            slew=(Y**2+(root(top)*Y+B*peak)**2/(B-top)+B*top*g2/4)/B
            return peak,slew
        L=[];R=[]
        while P:
            L.append(P[0]);R.append(P[-1])
            P=[tuple((x+y)/2 for x,y in zip(u,v)) for u,v in zip(P,P[1:])]
        return tuple(map(max,zip(split(L,l-1),split(R[::-1],l-1))))
    return split(points,depth)
from math import isqrt
peak,slew=hull(raw,5)
print('peak and slew below',isqrt(int(peak))+1,isqrt(int(slew))+1)
assert 8*F(7**71,fac(71))+4*3**7*(F(15**170,fac(170))+F(85,10**35)+F(5,10**39))+2*3**7*F(1,10**30)+F(71,10**22)+F(30*3**7,10**39)<F(1,10**19)
t=F(1,100)
E=1/sum(5**j*F(1,fac(j)) for j in range(40))
w=288*t**3*E
r=4*(12*t*t*E+2*w)
assert peak<31**2 and slew<2482**2
U=[[F(x+y,10**7) for x,y in zip(v+[0,0],[0,0]+v)] for v in raw]
def end(j):
    return sum(sum((-1)**(i//2)*fac(i+j)*v[i]/(fac(j)*fac(i-j)) for i in range(j,len(v)) if i%2==k)**2 for k in [0,1] for v in U)
assert all(end(j)==0 for j in range(3))
D=F(6698,100000)
assert D*D+F(1,10**9)<d<F(671,10000)**2-F(1,10**9)
cost=F(4,5)*(F(88,7)*F(31,36)*t*t/F(244,100)+r/2)
P=one+F(1,10**9)+2*cost
assert one-F(1,10**9)-2*cost-w>F(67,1000) and P<F(77,1000)
a=F(54,1000)
assert F(4,5)*(F(671,10000)+r)<a
b=(1-w)*F(16,25)*(D-r)
n,m=43000,47000
L,R=F(4,5),F(35,100)
assert 2*F(67,1000)*(1-P)>F(12,100)
assert F(22,7)<4*F(12,100)*(m-2)*F(13,1000)**2
cross=R/L*(2*a*F(16,100))*(2*a*L+F(13,1000))/m
V=P/n+(1+(R/L)**2)*(P-(b*L)**2)/m+cross
delta=F(67,100000)
risk=(V+(R*delta)**2)/(b+delta)**2
print('risk upper billionths',int(risk*10**9)+1)
assert risk<F(2028031,10**9)
def cells(raw):
    m=len(raw[0])+1
    cols=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in raw]
    def coeff(v,r,k):
        return sum(v[n]*(-1)**((r-n)//2+n+j)*comb(n,j)**2*comb(m-n,k-j) for n in range(r,m+1,2) for j in range(max(0,k+n-m),min(n,k)+1))
    points=[tuple(F(coeff(v,r,k),10**7*comb(m,k)) for v in cols for r in range(2)) for k in range(m+1)]
    def up(x):return F(isqrt(int(x*10**12))+1,10**6)
    def visit(P,l):
        assert l<=15
        r=F(1,2**l)
        L=[];R=[]
        while P:
            L.append(P[0]);R.append(P[-1])
            P=[tuple((x+y)/2 for x,y in zip(u,v)) for u,v in zip(P,P[1:])]
        P=R[::-1]
        ts=[]
        for j in range(m+1):
            ts.append(up(F(800,999)*sum(x*x for x in P[0])*comb(m,j)**2*4**j))
            P=[tuple(y-x for x,y in zip(u,v)) for u,v in zip(P,P[1:])]
        Z=sum(ts);Y=sum(j*t for j,t in enumerate(ts))/r
        b=F(7,2)
        if r*Z**2<F(1,5):
            H=up(1/(F(1,5)-r*Z**2))
            v=H*Z
            if v<b:
                u=up(b*b+v*v)
                g=H*(Y+b*b*Z/2)
                d=g*(1+v*up(1/(b*b-v*v)))/b
                A=3*d*(v+u)/b
                k=u*v/2
                n=int(r*(k+A))+1
                if n<18 and A*3**n<2**22:return [(l,n,int(d*3**n)+1)]
        return visit(L,l+1)+visit(R[::-1],l+1)
    return visit(points,0)
leaves=cells(raw)
print(len(leaves),max(leaves),max(x[1] for x in leaves))
assert len(leaves)==164 and max(l for l,exp_bound,M in leaves)==8
assert sum(F(1,2**l) for l,exp_bound,M in leaves)==1
unit=F(1,2**36)
degrees=[]
for l,exp_bound,M in leaves:
    assert M<=2**22
    for degree in range(3,61):
        tail=F(M,2**degree)
        val=tail+(degree+1)*unit
        der=(degree+2)*tail+degree*(degree+1)*unit/2
        error=val+(val+unit)+4*(der+unit)
        deriv=der+2*(val+unit)+2*(der+unit)
        if 3*error<F(1,10**6) and 3*deriv*2**(l+1)<F(1,100):
            degrees.append(degree)
            break
    else: raise AssertionError
words=5*(sum(d+1 for d in degrees)+2*(len(leaves)+1))
print('degrees',min(degrees),max(degrees),'signed words',words,'bytes',8*words)
eps=F(1,10**6)
assert 2*eps**2<F(65,10**7)**2
tv=4*eps
a+=2*tv
P+=tv
b-=2*tv
assert 2*(F(67,1000)-tv)*(1-P)>F(12,100)
gap=2*a*F(16,100)+4*tv
cross=R/L*(gap*(2*a*L+F(13,1000))+2*tv*(2+4*gap))/m
V=P/n+(1+(R/L)**2)*(P-(b*L)**2)/m+cross
risk=(V+(R*delta)**2)/(b+delta)**2
print('polynomial drive risk upper billionths',int(risk*10**9)+1)
assert risk<F(2028031,10**9)
