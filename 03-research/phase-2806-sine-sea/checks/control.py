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
sea=[0]*2001
for j in range(3999,-1,-1):
 x=(2*j+1)*H//200
 c=trig(x)
 for k in [1,2]:
    r=(k*p0)**2
    assert abs(r-x*x)>H**2//1000
    sea[j//2]+=max(0,2*r*(H-(-1)**k*c)*Q*H**2//(p0*(r-x*x)**2*100))
for j in range(1999,-1,-1):sea[j]+=sea[j+1]
def rows(h):
 u=h*H//100
 return [(wave(m,u+k*p0//2)+(-1)**(k+1)*wave(m,u-k*p0//2))*707106781186547//Q for k in [1,2] for m in mom]
def det(z):a,b,c,d=z;return abs(a*d-b*c)
def norm(z):return sum(x*x for x in z)
def info(y,m,d):
 return 16*d*d*m*10**9*10000//(25*m*m*10000-16*d*d*y*y)//Q+1
peak=[0]*3
old=rows(-2000)
for h in range(-1999,2001):
 z=rows(h)
 delta=norm([a-b for a,b in zip(z,old)])
 assert delta<=Q**2//40000
 t=min(norm(z),norm(old))//Q-delta//(4*Q)-Q//100000
 d=max(det(z),det(old))//Q+delta//(8*Q)+Q//200000
 l=min(Q//4,max(0,sea[max(h,0)]-Q//80000))
 m=2*t//5+4*l*(5*Q-4*(t+Q//100)-2*l)//(25*Q)
 assert 5*m>4*d and m>0
 for i,y in enumerate([0,17,76]):
    peak[i]=max(peak[i],info(y,m,d))
 old=z
print(peak)
for y,v,b in zip([0,17,76],peak,[26242,26627,37000]):
    assert v<1000*b
    assert F(8,5)*F(79,800)**2/(1-F(y,100)**2)<F(b,10**6)
J=39600*F(48,100)**2*F(26627,10**6)+50400*F(32,100)**2*F(37,1000)
assert J<434
R=F(206,100000)
assert R*434<F(946,1000)**2 and 1-R*434>F(324,1000)**2
assert F(328,1000)**2<2*(1-F(946,1000))
assert F(208,10)**2<434
assert ((F(22,7)-F(328,1000))/F(324,1000)-F(157,100))/F(208,10)<F(35,100)
print('path Fisher below 434, worst squared risk above .002060')
