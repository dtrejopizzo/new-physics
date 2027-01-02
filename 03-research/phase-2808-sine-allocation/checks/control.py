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
from math import isqrt
Q=10**15
def inner(a,b):
 return sum(x*y*(-1)**((i-j)//2)/(i+j+1) for i,x in enumerate(a) for j,y in enumerate(b) if (i+j)%2==0)/S**2
G=[inner(co[i],co[j]) for i,j in [(0,0),(1,1),(0,1)]]
der=[[2*j*x for j,x in enumerate(a) if j] for a in co]
print('trace and derivative ceilings',*[int(sum(inner(a,a) for a in l)*1000)+1 for l in [co,der]])
print('gram',*[int(x*10000) for x in G])
assert sum(G[:2])<F(249,1000) and sum(inner(a,a) for a in der)<19
assert max(sum(map(abs,a)) for a in co)<10000*S
H=10**48
assert 10000*F(33**180,fac(180))<F(1,10**22)
mom=[[int(H*sum(x*(-1)**((n-j)//2)/(n+j+1) for j,x in enumerate(a) if (n+j)%2==0)/S) for n in range(180)] for a in co]
def wave(m,u):
 v=0
 for n in range(179,-1,-1):
    v=m[n]+v*u//((n+1)*H)
 return v*Q//H
p0=int(p*H)
def trig(x):
 a=H
 for n in range(180,0,-2):
    a=H-a*x*x//(H*H*n*(n-1))
 return a
assert F(40**182,fac(182))<F(1,10**30)
def cs(x):return trig((x+p0)%(2*p0)-p0)
bins=[[0]*3 for j in range(13601)]
for j in range(128000,6399,-1):
 x=(2*j+1)*H//1600
 c=cs(x)
 h=min(j,13600)
 for k in [1,2]:
    r=(k*p0)**2
    bins[h][k-1]+=2*r*(H-(-1)**k*c)*Q*H**2//(p0*(r-x*x)**2*800)
 bins[h][2]-=4*p0*cs(x-p0//2)*Q*H**2//((p0*p0-x*x)*(4*p0*p0-x*x)*800)
for j in range(13599,6399,-1):
 bins[j]=[a+b for a,b in zip(bins[j],bins[j+1])]
def rows(h):
 u=int(h*H//100)
 return [(wave(m,u+k*p0//2)+(-1)**(k+1)*wave(m,u-k*p0//2))*707106781186547//Q for k in [1,2] for m in mom]
def det(z):a,b,c,d=z;return abs(a*d-b*c)
def norm(z):return sum(x*x for x in z)
ys=[0,16,64,77];peak=[0]*4
old=rows(-2000)
for n in [*range(-1999,401),*[F(j,16) for j in range(6401,13601)],*range(851,2001)]:
 h=n
 z=rows(h)
 delta=norm([a-b for a,b in zip(z,old)])
 assert delta<=Q**2//40000
 t=min(norm(z),norm(old))//Q-delta//(4*Q)-Q//100000
 d=max(det(z),det(old))//Q+delta//(8*Q)+Q//200000
 m=2*t//5
 r=Q
 if h<=400:
    l=Q//20
    assert sum(bins[6400][:2])>l+Q//80000
    m+=4*l*(5*Q-4*(t+Q//100)-2*l)//(25*Q)
 elif h<=850:
    t+=Q//100000-Q//20000000
    d-=Q//200000-Q//40000000
    a,b,c=bins[int(h*16)]
    e=Q//500000
    a-=e;b-=e;c=c
    assert min(a,b)>0 and a*b>c*c
    s=a+b
    assert s<Q//10

    def cross(v):
        i,j,k,l=v
        return b*(i*i+j*j)+a*(k*k+l*l)-2*c*(i*k+j*l)
    u=min(cross(z),cross(old))//Q**2-s//10000000-1
    f=max(0,8*u//25+16*(a*b-c*c)//(25*Q))
    tr=4*s//5+2*(max(norm(z),norm(old))//Q+Q//20000000+1)//5+2
    up=max(cross(z),cross(old))//Q**2+s//10000000+2
    m=(4*s+2*t)//5-2*((8*up)//25+16*(a*b-c*c)//(25*Q)+2)
    assert tr<Q//5
    r=min(Q,4*d*d*Q**2//((4*d*d+25*f*Q)*(Q-tr)+4*d*d*m+25*f*f)+1)
 assert m>0
 for i,y in enumerate(ys):
    peak[i]=max(peak[i],16*d*d*10000*10**9//(25*m*(10000*Q-r*y*y))+1)
 old=z
print(peak)
caps=[25991,26444,35964,43579]
assert all(v<1000*b for v,b in zip(peak,caps))
def cost(y):
    l,h=(0,2) if y<=F(64,100) else (2,3)
    assert 0<=y<=F(77,100)
    t=(10000*y*y-ys[l]**2)/(ys[h]**2-ys[l]**2)
    return 1/(10**6*((1-t)/caps[l]+t/caps[h]))
N=10000
k=F(104,1000)
g=0
z=F(0)
R=F(20281,10**7)
def vis(x):return F(4,5)+k*(F(49,400)-x*x)/2
def root(a):return isqrt(int(a*Q*Q))
for j in range(3500):
    x=F(j,N);w=x+F(1,N)
    v=vis(x);p=k*x;t=v-p*x
    A=cost(v*w-z)
    B=cost(F(4,5)*v+z+F(4,10*N))
    C=cost(F(4,5)*v-z)
    a,b,c=map(root,(A,B,C))
    q=F(int(min((a*t+b*F(4,5)*p)/(a+b),(a*t-c*F(4,5)*k*w)/(a+c))*10**9),10**9)
    assert F(3,10)<q<F(4,10) and z<F(16,100)
    J=90000*max(A*(t-q)**2,B*(q-F(4,5)*p)**2,C*(q+F(4,5)*k*w)**2)
    speed=Q-1-root(J*(R-F(g,Q)**2))
    assert speed>0
    g+=speed//N
    z+=q/N
    if g*g>R*Q**2:break
print('steps',j+1,'bias lower in 1e-15',g)
assert g*g>R*Q**2
