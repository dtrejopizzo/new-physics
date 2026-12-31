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
eta=F(99,100)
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
a1=root(L[2]*tail)+root(L[2]*B[2])/d
a2=2*(F(61,1000000)*L[2]+7*root(L[4]*tail))+4*root(L[4]*B[4])
a3=q(6)+root(L[6]*tail)+3*root(L[6]*B[2])/d**4
a5=F(3,2)*root(L[4]*L[6])/d**5
risk=max(map(bound,range(800)))+F(44,1000)*a1+F(102,100)*a2+a3+a5+3*tail
print('risk upper millionths',risk*10**6//1+1)
def V(x):return x*(1-x)
n=96000
m=N-n
bv=(V(b+v0)+V(b))/(n*v0*v0)+2*V(b)/(m*v0*v0)
lv=R*R*(V(b+v0)+V(b))/(n*v0*v0)+w*w*bv
bm=1/(m*v0)
lm=max((R+w)/(n*v0),w*bm)
cut=F(24,100)
assert cut**2/(2*(bv+bm*cut/3))>27
l4=moments(lv,lm)[4]
b4=moments(bv,bm)[4]
second=lv+2*(bm*lv+13*root(l4*tail))+5*root(l4*b4)
direct=(root(second)+q(4500))**2+3*tail
print('direct upper millionths',direct*10**6//1+1)
for r in (F(45,100),F(48,100),F(1,2)):
    floor=1/(N*s*s*r*r/V(r*(p-w*s))+F(987,100)/w**2)
    print('stored lower millionths',r,floor*10**6//1)
a=F(1004,1000)
def bias_bound(i):
    t=F(i,10000)
    x=t+F(1,10000)
    lo=sinlo(t)/(1-k*(1-coslo(t)-t**8/40320))
    hi=(sinlo(x)+x**9/fac(9))/(1-F(325,1000)*(1-coslo(x)))
    return max(x-a*lo,a*hi-t)
bias=max(map(bias_bound,range(8000)))
better=(a*root(second)+bias)**2+3*tail
print('linear correction bias millionths',1+bias*10**6//1,'upper millionths',1+better*10**6//1)
for r in (F(1,2),F(51,100),F(52,100),F(53,100)):
    avg=F(7,10)/V(r*p)+F(3,10)/V(r*(p-w*s))
    floor=1/(N*s*s*r*r*avg+F(987,100)/w**2)
    print('stored chord lower millionths',r,floor*10**6//1)
assert risk<q(6887)<q(6894)
assert better<q(11100)<q(11239)<floor
assert 1+2/v0<13 and 1+1/(eta*v0)<7
assert (3-2*cut)/(1-cut)**2<5
assert w-sinlo(w)/(1-k*(1-coslo(w)-w**8/40320))<q(4500)
