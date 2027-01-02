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
gram,sea=zip(*(form(co[i],co[j]) for i,j in ij))
print('gram sea ppm',*[int(x*10**6) for x in (*gram,*sea)])
a,b,c=[float(x) for x in (1-gram[0],1-gram[1],-gram[2])]
u,v,w=map(float,sea)
def moments(x,y):
    r=(a+2*c*x+b*(x*x+y*y))/2
    s=(u+2*w*x+v*(x*x+y*y))/2
    P=((a+c*x+b*y)**2+(c+b*x-c*y)**2)/4
    N=((a+c*x-b*y)**2+(c+b*x+c*y)**2)/4
    return P,(P+s)*(r-N-s)
def estimate(i,j):
    x,y=moments(i/100,j/100)
    return 1-x*x/y
_,i,j=min((estimate(i,j),i,j) for i in range(-100,101) for j in range(101))
print('exploratory hundredths',i,j)
a,b,c=1-gram[0],1-gram[1],-gram[2]
u,v,w=sea
l=F(65,10**7)
for i,j in ((0,100),(49,48)):
    x,y=F(i,100),F(j,100)
    assert x*x+y*y<=1
    P,D=moments(x,y)
    margin=F(1,10**12)
    assert P>margin+2*l and D>0
    cap=1-(P-margin-2*l)**2/(D+margin+6*l+4*l*l)
    print(i,j,'score factor upper ppm',int(cap*10**6)+1)
R=F(35,100)
L=F(4,5)
def price(k):
    return max((L-k)**2/(1-(R*(L-k))**2),k*k/(1-(L*L+R*k)**2))
J,k=min((price(F(i,1000)),F(i,1000)) for i in range(401))
assert k*R<=F(16,100)
risk=1/(10**5*cap*J+(F(22,7)/R)**2)
print('path',k,'risk lower billionths',int(risk*10**9))
assert cap<F(10073,100000) and risk>F(40505,10**8)
