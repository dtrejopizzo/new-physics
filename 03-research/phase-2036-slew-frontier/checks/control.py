from fractions import Fraction as F
from math import comb, factorial as fac
def q(x):return F(x,10**6)
D=q(214927)
R=D/q(19048)
b=F(54,1000)
N=100000
w=F(4,5)
def I(p):return (1-b)/(1-p)+b/p+(1-2*b)**2/(p+b-2*p*b)
p=b+F(9,10)*q(214922)
s=F(9,10)*q(19050)
lower=1/(N*s*s*(7*I(p)+3*I(p-w*s))/10+F(987,100)/w**2)
print('lower millionths',lower*10**6//1)
eta=F(996,1000)
def W(x):return x*(1/eta-x)
def var(v):
    return ((R**2+w*w)*W(b+v)+w*w*W(b))/(N*v*v)
v0=F(174,1000)
assert var(v0)<F(77,10000)
assert (W(b+v0)+W(b))/(N*v0*v0)<F(82,1000000)
assert (R+w)/(N*v0*eta)<F(71,100000)
assert 1/(N*v0*eta)<F(61,1000000)
def moments(v,m):
    z=[1,0]
    for n in range(2,7):
        z.append(sum(comb(n-1,k-1)*v*m**(k-2)*z[n-k] for k in range(2,n+1)))
    return z
L=moments(F(77,10000),F(71,100000))
B=moments(F(82,1000000),F(61,1000000))
print('moments',[(x*10**9//1)+1 for x in L],B[4]*10**12//1)
for t,v,m in [(F(7,100),F(82,1000000),F(61,1000000)),(F(66,100),F(77,10000),F(71,100000))]:
    assert t*t/(2*(v+m*t/3))>27
assert sum(F(27**i,fac(i)) for i in range(65))>5*10**11
def coslo(t):return 1-t*t/2+t**4/24-t**6/720
def sinlo(t):return t-t**3/6+t**5/120-t**7/5040
k=q(69649)/D
assert k>F(324,1000) and q(69652)/q(214922)<F(325,1000)
assert (1-coslo(w))*F(325,1000)<F(1,10)
assert F(9,10)*(q(145273)+q(69649)*coslo(w))>v0
def bound(i):
    t=F(i,1000)
    x=t+F(1,1000)
    y=sinlo(t)/(1-k*(1-coslo(t)-t**8/40320))
    v=F(9,10)*(q(145273)+q(69649)*coslo(x))
    bias=x-y+y**5/20
    return bias*bias+(1-y**4/4)**2*var(v)+bias*x**3*var(v)
print('leading millionths',max(map(bound,range(800)))*10**6//1+1)
assert lower>q(6894)
assert max(map(bound,range(800)))<q(6700)
assert L[4]<q(179) and L[6]<q(7) and B[4]<F(21,10**9)
assert F(71,100000)*F(77,10000)<q(6)
assert w-sinlo(w)/(1-k*(1-coslo(w)-w**8/40320))+w**5/20<F(22,1000)
assert sum(F(comb(10,j),400)*w**(10-j) for j in range(5,11))+F(6,10)<F(3,2)
tail=F(1,10**11)
d=F(93,100)
def root(x):
    from math import isqrt
    return F(isqrt((x*10**24)//1)+1,10**12)
cov=F(15,100000)
assert (R*q(19050)/eta+w*F(26,100))/(N*v0**2)<cov
a1=8*root(L[2]*tail)+cov+root(L[2]*B[4])/d
a2=2*(F(61,1000000)*L[2]+7*root(L[4]*tail))+4*root(L[4]*B[4])
a3=q(6)+22*root(L[6]*tail)+3*(3*L[2]*cov+4*F(71,100000)*F(61,1000000)*L[2])+9*root(L[6]*B[4])
def quartic(i):
    y=F(i,1000)
    x=y+F(1,1000)
    m=F(71,100)
    return -y*y+F(11,1000)*x+F(525,1000)*x**6+(x/2-F(63,100)*y**5)*m+max(abs(F(525,1000)*z**4-F(1,10)) for z in (x,y))*m**2+sum(F(comb(10,j),400)*x**(10-j)*m**(j-4) for j in range(7,11))
assert max(map(quartic,range(800)))<F(9,100)
risk=max(map(bound,range(800)))+F(44,1000)*a1+F(102,100)*a2+a3+F(9,100)*L[4]/d**4+3*tail
assert w**2*(F(1,3)-2/F(987,100))<F(84,1000)
direct=1/(N*(q(1293)+q(35)*F(24,100)+q(500)*F(84,1000))+F(987,100)/w**2)
print('stored upper millionths',risk*10**6//1+1,'direct lower millionths',direct*10**6//1)
assert risk<direct

assert W(b+q(216000))+W(b)<F(26,100)
assert 6/d**5<9
assert 1+1/(eta*v0)<7
assert F(66,100)/d< F(71,100)
assert risk<q(6669)<q(6677)<direct
# Dimensionless peak 4, slew 16, lifetime 240 aperture lengths.
assert F(987,100)<10 and F(22,7)**2>F(987,100)
assert (F(9,20)*2)**2>F(22,7)/4
assert 1-(F(1,2)+F(9,20))/240>eta
assert sum(F(2**i,fac(i)) for i in range(6))>F(20,3)
assert max(map(bound,range(800)))<q(6611)
