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
bins=[[0]*3 for j in range(2001)]
for j in range(3999,799,-1):
 x=(2*j+1)*H//200
 c=trig(x)
 for k in [1,2]:
    r=(k*p0)**2
    bins[j//2][k-1]+=2*r*(H-(-1)**k*c)*Q*H**2//(p0*(r-x*x)**2*100)
 bins[j//2][2]+=4*p0*trig(x-p0//2)*Q*H**2//((p0*p0-x*x)*(4*p0*p0-x*x)*100)
for j in range(1999,399,-1):
 bins[j]=[a+b for a,b in zip(bins[j],bins[j+1])]
def rows(h):
 u=h*H//100
 return [(wave(m,u+k*p0//2)+(-1)**(k+1)*wave(m,u-k*p0//2))*707106781186547//Q for k in [1,2] for m in mom]
def det(z):a,b,c,d=z;return abs(a*d-b*c)
def norm(z):return sum(x*x for x in z)
ys=[0,19,64,74];peak=[0]*4
old=rows(-2000)
for h in range(-1999,2001):
 z=rows(h)
 delta=norm([a-b for a,b in zip(z,old)])
 assert delta<=Q**2//40000
 t=min(norm(z),norm(old))//Q-delta//(4*Q)-Q//100000
 d=max(det(z),det(old))//Q+delta//(8*Q)+Q//200000
 m=2*t//5
 r=Q
 if h<=400:
    l=Q//20
    assert sum(bins[400][:2])>l+Q//80000
    m+=4*l*(5*Q-4*(t+Q//100)-2*l)//(25*Q)
 elif h<850:
    a,b,c=bins[h]
    e=Q//100000
    a-=e;b-=e;c=abs(c)
    assert min(a,b)>0 and a*b>c*c
    s=a+b
    assert s<Q//10
    m+=4*s*(5*Q-4*(t+Q//100)-2*s)//(25*Q)
    def cross(v):
        i,j,k,l=v
        return b*(i*i+j*j)+a*(k*k+l*l)-2*c*abs(i*k+j*l)
    u=min(cross(z),cross(old))//Q**2-s//50000-1
    f=max(0,8*u//25+16*(a*b-c*c)//(25*Q))
    tr=4*s//5+2*(max(norm(z),norm(old))//Q+Q//100000+1)//5+2
    assert tr<Q//5
    r=min(Q,4*d*d*Q**2//((4*d*d+25*f*Q)*(Q-tr)+4*d*d*m)+1)
 assert m>0
 for i,y in enumerate(ys):
    peak[i]=max(peak[i],16*d*d*10000*10**9//(25*m*(10000*Q-r*y*y))+1)
 old=z
print(peak)
caps=[26245,26903,36479,42098]
for y,v,b in zip(ys,peak,caps):
    assert v<1000*b and F(8,5)*F(79,800)**2/(1-F(y,100)**2)<F(b,10**6)
def chord(i,y):
    l,u=[F(x,100)**2 for x in ys[i:i+2]]
    return (caps[i]+(caps[i+1]-caps[i])*(y*y-l)/(u-l))/10**6
R=F(206,100000)
z=0
for j in range(1,3501):
    x=F(j,10000)
    J=39600*F(52,100)**2*chord(0,F(52,100)*x)+50400*F(28,100)**2*chord(2,F(64,100)+F(28,100)*x)
    w=J*(R-F(z,Q)**2)
    speed=Q-1-isqrt(int(w*Q**2))
    assert speed>0
    z+=speed//10000
    if z*z>R*Q**2:break
print(j,z)
assert z*z>R*Q**2
