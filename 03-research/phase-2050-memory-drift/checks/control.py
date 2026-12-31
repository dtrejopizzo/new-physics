from fractions import Fraction as F
from math import comb, factorial as fac
def q(x):return F(x,10**6)
D=q(214927)
R=D/q(19048)
b=F(54,1000)
N=100000
w=F(4,5)
eta=F(996,1000)
def W(x):return x*(1/eta-x)
def moments(v,m):
    z=[1,0]
    for n in range(2,7):
        z.append(sum(comb(n-1,k-1)*v*m**(k-2)*z[n-k] for k in range(2,n+1)))
    return z
v0=F(174,1000)
def coslo(t):return 1-t*t/2+t**4/24-t**6/720
def sinlo(t):return t-t**3/6+t**5/120-t**7/5040
k=q(69649)/D
assert k>F(324,1000) and q(69652)/q(214922)<F(325,1000)
assert (1-coslo(w))*F(325,1000)<F(1,10)
assert F(9,10)*(q(145273)+q(69649)*coslo(w))>v0
def root(x):
    from math import isqrt
    return F(isqrt((x*10**24)//1)+1,10**12)

eps=F(400,1000000)
scale=1-2*eps
Y=F(81,100)
delta=eps*(R+w)*(1+2*w/11)/(2*scale)
assert R<12 and delta<Y-w
# covariance matrix perturbation
err=eps*q(235000)/eta+eps*q(235000)**2
def var(v,x):
    return ((R*R+x*x)*W(b+v)+x*x*W(b)+(R+2*x)**2*err)/(N*(scale*v)**2)
vB=(W(b+v0)+W(b)+4*err)/(N*(scale*v0)**2)
vL=var(v0,Y)+2*delta*R*q(19050)/(eta*N*(scale*v0)**2)
mL=(R+2*Y)/(eta*N*scale*v0)
mB=2/(eta*N*scale*v0)
cov=(R*(q(19050)/eta+2*err)+Y*(F(26,100)+4*err))/(N*(scale*v0)**2)
cov+=2*delta*R*q(19050)/(eta*N*(scale*v0)**2)
print('caps',*[1+t*10**9//1 for t in (delta,vL,vB,mL,mB,cov)])
L=moments(vL,mL);B=moments(vB,mB)
d=F(92,100);tail=F(1,10**11)
a1=8*root(L[2]*tail)+cov+root(L[2]*B[4])/d
a2=2*(mB*L[2]+7*root(L[4]*tail))+5*root(L[4]*B[4])
a3=mL*vL+22*root(L[6]*tail)+3*(3*vL*cov+4*mL*mB*vL)+10*root(L[6]*B[4])
def bound(i,a):
    t=F(i,5000);x=t+F(1,5000)
    y=sinlo(t)/(1-k*(1-coslo(t)-t**8/40320))
    v=F(9,10)*(q(145273)+q(69649)*coslo(x))
    bias=x-y+a*y**5+delta
    z=x+delta
    H=var(v,z)+2*delta*R*q(19050)/(eta*N*(scale*v)**2)
    return bias*bias+2*bias*a1+((1-5*a*max(0,y-delta)**4)**2+20*a*bias*z**3)*(H+a2)+F(116,100)*a3+F(15,100)*L[4]/d**4+3*tail

assert eps==F(4,100)**2/4
assert 11<q(214922)/q(19050) and W(b+q(216000))+W(b)<F(26,100)
assert 1+1/(eta*scale*v0)<7
for t,v,m in [(1-d,vB,mB),(F(66,100),vL,mL)]:
    assert t*t/(2*(v+m*t/3))>27
assert sum(F(27**i,fac(i)) for i in range(65))>5*10**11
assert 6/d**5<10 and 3/d**4<5
a=F(75,1000)
M=F(72,100)
assert F(66,100)/d<M
def coeff(i):
    y=F(i,1000)
    x=y+F(1,1000)
    # |theta-y'| <= .012
    cubic=20*a*x*x+20*a*F(12,1000)*x*x+120*a*a*x**7
    c4=-20*a*y*y+10*a*F(12,1000)*x+210*a*a*x**6
    c5=max(abs(-10*a*y+252*a*a*x**5),abs(-10*a*x+252*a*a*y**5))+2*a*F(12,1000)
    c6=max(abs(-2*a+210*a*a*t**4) for t in (x,y))
    return cubic,c4+c5*M+c6*M*M+sum(comb(10,j)*a*a*x**(10-j)*M**(j-4) for j in range(7,11))
print('cubic, fourth caps',*[max(v)*10**6//1+1 for v in zip(*(coeff(i) for i in range(810)))])
print('a3',a3*10**9//1)
print('risk',max((bound(i,a)*10**9//1+1,i) for i in range(4000)))
assert all(c<F(116,100) and d4<F(15,100) for c,d4 in map(coeff,range(810)))
assert all(F(i+1,5000)-sinlo(F(i,5000))/(1-k*(1-coslo(F(i,5000))-F(i,5000)**8/40320))+delta<F(12,1000) for i in range(4000))
assert max(bound(i,a) for i in range(4000))<q(6667)<q(6691)
assert 1-F(6667,6691)>F(35,10000)
