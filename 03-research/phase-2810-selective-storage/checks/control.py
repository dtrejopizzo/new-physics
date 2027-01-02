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
omega=F(23,2)
raw=[[790030468, 686733539, 2232837563, 8146618797, 12818083781, 10624895312, 4843627853, 589987341, -1209803441, -678296549, 617789955, 792573085, 614738168, -59627358, -347220463, -387411423, -177093088, 43315924, 190678105, 233073857, 205435600, 148219989, 91851651, 49620067, 23277866, 9164723, 2676883, 211141, -454204, -465096, -317311, -181364, -92766, -43716, -19286, -8046, -3194, -1211, -441, -156, -53, -16, -5, -3, -1, 1, 0, -1, 0, 1], [-890695865, -7396733879, -11543467826, -4532807733, 5797932386, 9407651166, 7284871371, 3740549740, 960698940, 157101218, 222849069, 29307524, 29707106, -182668660, -96035463, -18395785, 93462000, 110192838, 69909274, -1158434, -60193185, -91355532, -94779098, -80756234, -60109466, -40322565, -24827229, -14203193, -7615398, -3852075, -1847646, -843848, -368231, -153971, -61842, -23911, -8919, -3214, -1118, -377, -126, -41, -10, -2, -3, -2, 2, 2, -2, -2]]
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
    assert min(m0[:2])>F(1,1000) and det([x-e for x,e in zip(m0,[F(1,1000),F(1,1000),0])])>0 and max(g[0],g[1])+abs(g[2])<2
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
D=F(633,10000)
assert D**2+F(1,10**9)<d<F(634,10000)**2-F(1,10**9)
b=F(4048,100000)
P=F(6937,100000)
assert one+F(1,10**9)+2*cost<P
assert one-F(1,10**9)-2*cost-F(1,10**5)>F(67,1000)
assert (1-w)*F(16,25)*(D-r)>b
assert F(4,5)*(F(634,10000)+r)<F(51,1000)
n,m=43000,47000
L,R=F(4,5),F(35,100)
assert 2*F(67,1000)*(1-P)>F(12,100)
assert F(22,7)<4*F(12,100)*(m-2)*F(13,1000)**2
a=F(51,1000)
cross=R/L*(2*a*F(16,100))*(2*a*L+F(13,1000))/m
V=P/n+(1+(R/L)**2)*(P-(b*L)**2)/m+cross
delta=F(67,100000)
risk=(V+(R*delta)**2)/(b+delta)**2
print('risk upper billionths',int(risk*10**9)+1)
assert risk<F(2028031,10**9)
B=[[F(x,10**10) for x in v] for v in raw]
assert sum(sum((-1)**(j//2)*(4*j+6)*x for j,x in enumerate(v) if j%2==k)**2 for k in (0,1) for v in B)<19**2
assert sum(8*(2*i+3)*(2*j+3)*(min(i,j)+1)*(min(i,j)+2)*(-1)**((i-j)//2)*x*y for v in B for i,x in enumerate(v) for j,y in enumerate(v) if (i-j)%2==0)<322**2
N=160000
W=27900
assert 2*F(314,100)*N/36>W and 2*F(22,7)*N/36+omega<28000
assert F(38**2,9*W**3)<F(28,10**7)**2
assert 322+2*omega*(7+omega)+omega**2<900
assert F(900,W**2)<F(12,10**7)
assert F(4*100,15*W**5)*(7*7)**2<F(1,10**8)**2
assert 2*F(402,100)**2<36
tv=F(24,10**6)
b-=2*tv
P+=tv
a+=2*tv
assert F(67,1000)-tv>F(66,1000)
assert 2*F(66,1000)*(1-P)>F(12,100)
gap=2*a*F(16,100)+4*tv
cross=R/L*(gap*(2*a*L+F(13,1000))+2*tv*(2+4*gap))/m
V=P/n+(1+(R/L)**2)*(P-(b*L)**2)/m+cross
risk=(V+(R*delta)**2)/(b+delta)**2
print('finite risk upper billionths',int(risk*10**9)+1)
assert risk<F(2028031,10**9)
