from fractions import Fraction as F
from math import factorial as fac,comb
S=10**22
p=F('3.1415926535897932384626433832795028841971')
def coefficients(j):
    t=[F(int(10**35*(-1)**k*(p*j/2)**(2*k)/fac(2*k)),10**35) for k in range(85)]
    m=[sum(a*F(2,2*k+i+1) for k,a in enumerate(t)) if i%2==0 else 0 for i in range(71)]
    m=[F(int(x*10**30),10**30) for x in m]
    return [int(S*p**n/fac(n)*sum(comb(n,i)*F(21,20)**(n-i)*m[i] for i in range(n+1))) for n in range(71)]
u,v,w=map(coefficients,(1,3,9))
co=[[F(7*x+24*y,25) for x,y in zip(u,w)],v]
ij=[(0,0),(1,1),(0,1)]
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
for scale in [F(1001,1000),F(101,100),F(105,100),F(11,10)]:
    z=[[int(x*scale**i) for i,x in enumerate(y)] for y in co]
    gram,sea=zip(*(form(z[i],z[j]) for i,j in ij))
    gram,sea=([x*scale for x in arr] for arr in (gram,sea))
    def determinant(m):return m[0]*m[1]-m[2]**2
    d2=determinant(gram)
    a,b,c=gram
    M=[F(4,5)*(x+y/2) for x,y in zip(sea,(a*a+c*c,b*b+c*c,c*(a+b)))]
    den=(M[0]*b+M[1]*a-2*c*M[2]-2*determinant(M))/d2
    den+=F(8,25)*d2
    I=F(16,25)*d2/den
    both=determinant(M)/d2-F(4,25)*d2
    k=F(4,25)*d2
    kappa=k/(k+both*(1-den-both))
    print(scale,[int(x*10**7) for x in (d2,den,both,I,1/(16000*I/(1-kappa*F(78,100)**2)+(F(22,7)/F(35,100))**2))])
    if scale==F(1001,1000):
        assert F(12394,10**6)<d2<F(12395,10**6)
        assert F(36336,10**5)<den<F(36337,10**5)
        assert both>F(13581,10**6) and 1-den-both>F(623,1000)
        t=F(1,100)
        E=1/sum(5**j*F(1,fac(j)) for j in range(40))
        r=4*(12*t*t*E*scale+576*t**3*E)
        cost=F(4,5)*(F(88,7)*(scale*t)**2/F(244,100)+r/2)
        m=cost+6*r/(F(111,1000)-r)
        assert F(111,1000)**2<F(12393,10**6) and F(11134,100000)**2>F(12396,10**6)
        K=F(4,25)*(F(11134,100000)+r)**2
        J=4*K/(F(36335,10**5)-m)
        kap=K/(K+(F(1358,10**5)-m)*(F(623,1000)-m))
        J/=1-kap*F(78,100)**2
        lower=1/(16000*J+(F(22,7)/F(35,100))**2)
        print('extended prior risk floor billionths',int(lower*10**9))
assert lower>F(2035,10**6)
assert 8*F(8**71,fac(71))+4*3**8*(F(15**170,fac(170))+F(85,10**35)+F(5,10**39))+2*3**8*F(1,10**30)+F(71*3,10**22)+F(30*3**8,10**39)<F(1,10**18)
assert F(1001,1000)**70<2
guard=F(1,2000)
assert (F(100007,100000)*62*F(4,10**6))**2*guard<F(6,10**6)**2
assert F(22,7)/guard<6286 and 2*F(22,7)/guard**2<25143000
print('swap peak below 6286; slope below 25143000; exterior row below 6 ppm')
a=F(185,1000)-F(88,7)*t*t/F(244,100)
c=F(134,1000)+F(88,7)*t*t/F(244,100)
eta=F(4,5)
j=eta**2*(F(11134,100000)*c+r)
h=eta*r/2
assert j*j/(eta**2*(a*a-c*c))+2*(j+h)**2/(eta*(1-eta)*a)+(j+2*h)**2/(1-eta)**2<F(19,1000)
