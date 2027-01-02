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
from math import lcm,isqrt
N=400
L=lcm(*range(1,N+72))*25*S
Q=10**90
def atan(q):return sum((-1)**j*(Q//((2*j+1)*q**(2*j+1))) for j in range(85))
pi=16*atan(5)-4*atan(239)
assert 5**171>Q and 101**401*10**20<fac(401)
def dot(x,y):
    return sum(a*b*[1,0,-1,0][(i-j)%4]/(S*S*(i+j+1)) for i,a in enumerate(map(F,x)) for j,b in enumerate(y))
a,b,c=dot(co[0],co[0]),dot(co[1],co[1]),dot(co[0],co[1])
D=a*b-c*c
assert D>F(12,1000) and a+c>0 and a+b<1
def moments(row):
    return [sum(int(F(x*L,S*(i+j+1)))*[1,0,-1,0][(i-j)%4] for i,x in enumerate(row)) for j in range(N+1)]
m,n=map(moments,co)
def weight(k):
    t=Q
    x,y=m[0]*t,n[0]*t
    for j in range(1,N+1):
        t=t*k*pi//(32*j*Q)
        x+=m[j]*t
        y+=n[j]*t
    x,y=F(x,L*Q),F(y,L*Q)
    return (b*x*x+a*y*y-2*c*x*y)/(32*D)
W=10**12
values=[int(W*weight(k))+2 for k in range(-1024,1025)]
print('upper listed mass trillionths',sum(values))
def log_unit(a,b):
    assert b<=a<=2*b
    t=(a-b)*Q//(a+b)
    u=t
    total=0
    for j in range(12):
        total+=2*u//(2*j+1)
        u=u*t*t//(Q*Q)
    return total
ln2=log_unit(2,1)
def log_lower(a,b):
    s=0
    while 2*b<=a:
        b*=2
        s+=ln2
    return s+log_unit(a,b)
assert min(a,b)-abs(c)>F(49,1000) and a+b<F(25,100)
assert D+F(1,10**14)<F(1111,10000)**2
assert sum(map(abs,co[0]))<2000*S and sum(map(abs,co[1]))<2000*S
assert 7**71*10**19<fac(71)
assert F(44,7)**2*F(205,100)**3/3<121
assert F(44,7)**4*F(205,100)**5/5<12100
assert 2*((3+F(132,200))/200)**2/(32*F(49,1000))<F(69,100000)
for port,tau in [(43,21000000000),(55,18500000000),(56,18400000000),(57,18200000000),(58,18000000000),(60,17700000000),(100,12000000000),(200,4500000000),(350,690000000)]:
    assert F(tau,W)>=F(69,100000)
    penalty=sum((x-tau)*Q-tau*log_lower(x,tau) for x in values if x>tau)
    mass=F(32,31)*(F(32*tau,W)*F(port,100)**2+F(penalty,W*Q))
    l=F(65,10**7)
    vacuum=sum((-F(port,100)**2)**i/fac(i) for i in range(82))-l*l
    assert 0<vacuum<1
    tv=F(1111,10000)*mass*(1-vacuum/2)+2*F(142,100)*l+l*l
    risk=1/(23800*tv+(F(22,7)/F(35,100))**2)
    print(port,int(mass*10**6)+1,int(vacuum*10**6),int(risk*10**9))
    if port==57:assert risk>F(20539,10**7)
    if port==350:assert F(207,10**6)<risk<F(208,10**6)
