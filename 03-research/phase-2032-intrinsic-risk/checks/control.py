from fractions import Fraction as F
from math import factorial as fac, comb
pi=F(3141592653589793,10**15)
def atan(q,n):
    return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
assert pi<16*atan(5,16)-4*atan(239,5)<16*atan(5,15)-4*atan(239,6)<pi+F(1,10**15)
# K=integral e(t)cos(xt)dt, keeping 12 terms of each factor.
def mom(j):
    return F(2,j+1) if j%2==0 else F(0)
K=[(-1)**i*sum((-1)**j*(pi/2)**(2*j)*mom(2*i+2*j)/fac(2*j) for j in range(12))/fac(2*i) for i in range(12)]
err=2*(F(1,2*10**15)+F(8,5)**24/fac(24)+F(2,fac(24)))
assert err<F(1,10**13)
def absolute_moment(n):
    return sum(2*c*(F(1,2*i+n+1)-F(1,2*i+n+3)) for i,c in enumerate(K))
def cosine(j):
    return sum(F((-1)**i,fac(2*i))*absolute_moment(2*i+j) for i in range(12))
a,b=absolute_moment(0),absolute_moment(2)
c,d=cosine(0),cosine(2)
det=7*(b*c-a*d)
pref=F(72,100)*F(15,32)/(2*pi)
print('half-contrast lower approximation in millionths',pref*det*F(173205,100000)*10**6//4)
B=7*b-a
D=7*d-c
p0=F(8,10)*F(67,1000)+pref*(a*a+c*c+F(3,4)*(B*B+D*D))/4
extra=pref*F(173206,100000)*(a*B+c*D)/4
print('ref and additional cosine times 1e6',p0*10**6//1,extra*10**6//1)
assert all(abs(x)<3 for x in (a,b,c,d))
assert B*a+D*c>0 and 0<det<2
l,h=F(173205,100000),F(173206,100000)
assert l*l<3<h*h
pad=F(1,10**8)
A=2*(p0-F(8,10)*F(67,1000))
assert F(145,1000)+pad<A<F(146,1000)-pad
assert F(69,1000)+pad<2*extra*l/h<2*extra<F(70,1000)-pad
assert F(19,1000)+pad<pref*det*l/2<pref*det*h/2<F(193,10000)-pad
print([int(z*10**7) for z in (A,2*extra*l/h,2*extra,pref*det*l/2,pref*det*h/2)])
def q(x):return F(x,10**6)
assert q(145273)<A-pad<A+pad<q(145275)
assert q(69649)<2*extra*l/h-pad<2*extra+pad<q(69652)
assert q(19048)<pref*det*l/2-pad<pref*det*h/2+pad<q(19050)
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
def W(x):return x*(1-x)
def var(v):
    return ((R**2+w*w)*W(b+v)+w*w*W(b))/(N*v*v)
v0=F(174,1000)
assert var(v0)<F(75,10000)
assert (W(b+v0)+W(b))/(N*v0*v0)<F(8,100000)
assert (R+w)/(N*v0)<F(7,10000)
assert 1/(N*v0)<F(6,100000)
def moments(v,m):
    z=[1,0]
    for n in range(2,7):
        z.append(sum(comb(n-1,k-1)*v*m**(k-2)*z[n-k] for k in range(2,n+1)))
    return z
L=moments(F(75,10000),F(7,10000))
B=moments(F(8,100000),F(6,100000))
print('moments',[(x*10**9//1)+1 for x in L],B[4]*10**12//1)
for t,v,m in [(F(7,100),F(8,100000),F(6,100000)),(F(65,100),F(75,10000),F(7,10000))]:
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
assert (pi+F(1,10**15))**2<F(987,100)
assert lower>q(6894)
assert max(map(bound,range(800)))<q(6577)
assert L[4]<q(169) and L[6]<q(7) and B[4]<F(2,10**8)
assert F(7,10000)*F(75,10000)<q(6)
assert w-sinlo(w)/(1-k*(1-coslo(w)-w**8/40320))+w**5/20<F(22,1000)
assert sum(F(comb(10,j),400)*w**(10-j) for j in range(5,11))+F(6,10)<F(3,2)
tail=F(1,10**11)
d=F(93,100)
def root(x):
    from math import isqrt
    return F(isqrt((x*10**24)//1)+1,10**12)
a1=root(L[2]*tail)+root(L[2]*B[2])/d
a2=2*(F(6,100000)*L[2]+7*root(L[4]*tail))+4*root(L[4]*B[4])
a3=q(6)+root(L[6]*tail)+3*root(L[6]*B[2])/d**4
a5=F(3,2)*root(L[4]*L[6])/d**5
risk=q(6577)+F(44,1000)*a1+F(102,100)*a2+a3+a5+3*tail
print('risk upper millionths',risk*10**6//1+1)
assert risk<q(6820)<F(99,100)*lower
assert F(9,10)*(q(145275)+q(69652)*(coslo(w)+w**8/40320))<F(175,1000)
assert W(b+F(174,1000))*(q(214922)/q(19050))**2/(N*F(175,1000)**2)>q(7000)
