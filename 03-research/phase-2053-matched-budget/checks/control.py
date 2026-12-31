from fractions import Fraction as F
from math import comb, factorial as fac
def q(x):return F(x,10**6)
D=q(214927)
R=D/q(19048)
b=F(54,1000)
N=71776
w=F(4,5)
eta=F(996,1000)
def W(x):return x*(1/eta-x)
def moments(v,m):
    z=[1,0]
    for n in range(2,29):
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

assert R<12 and 11<q(214922)/q(19050) and W(b+q(216000))+W(b)<F(26,100)
assert 1+1/(eta*scale*v0)<7
v=q(10470);m=q(1040);vb=q(106);mb=q(161);rho=q(200)
assert vL<v and mL<m and vB<vb and mB<mb and cov<rho
d=F(92,100);tail=F(1,10**11)
assert (1-d)**2/(2*(vb+mb*(1-d)/3))>27
assert sum(F(27**i,fac(i)) for i in range(65))>5*10**11
from math import prod,isqrt
def upperroot(x):return F(1+isqrt((x*10**80)//1),10**40)
L=moments(v,m);G=moments(vb,mb)
def pairs(n):return prod(range(1,n,2)) if n%2==0 else 0
def gaussian(n):return pairs(n)*v**(n//2)
def error(n):
    j=n//2
    gap=L[n]-gaussian(n)
    if n%2==0 and j>=2:gap+=pairs(n)*comb(j,2)*m*m*v**(j-1)
    mixed=upperroot(v*vb)*(L[n-1]-gaussian(n-1))
    if n%2:
        mixed+=rho*gaussian(n-1)
        if j:mixed+=upperroot(v*vb)*pairs(n-1)*comb(j+1,2)*m*m*v**(j-1)
    mixed*=n
    mixed+=sum(comb(n,i)*mb*v*m**(i-2)*L[n-i] for i in range(2,n+1))
    return gap+n*mixed+F(n*(n+1),2)/d**(n+2)*upperroot(L[2*n]*G[4])+(1+7*n)*upperroot(L[2*n]*tail)
Q=10**30
def ceil(x):return -(-x//1)
E=[0]+[ceil(error(i)*Q) for i in range(1,15)]
print('moment radii',E)
def mul(X,Y):
    a,b=X;c,d=Y
    p=a*c,a*d,b*c,b*d
    return min(p)//Q,-(-max(p)//Q)
def add(X,Y):return X[0]+Y[0],X[1]+Y[1]
def scale2(X,n):return (X[0]*n,X[1]*n) if n>=0 else (X[1]*n,X[0]*n)
def point(x):return (x,x)
def bound(i):
    t=F(i,5000);x=t+F(1,5000)
    y=sinlo(t)/(1-k*(1-coslo(t)-t**8/40320))
    u=(sinlo(x)+x**9/fac(9))/(1-F(325,1000)*(1-coslo(x)))
    V=F(9,10)*(q(145273)+q(69649)*coslo(x))
    H=var(V,x+delta)+2*delta*R*q(19050)/(eta*N*(scale*V)**2)
    assert H<v
    Z=((y-delta)*Q//1,ceil((min(x,u)+delta)*Q))
    Zp=[point(Q)]
    for j in range(7):Zp.append(mul(Zp[-1],Z))
    f=[(-int(x*Q),-int(t*Q))]+[point(0)]*7
    for j,a in ((1,998),(3,-45),(5,26),(7,-116)):
        for h in range(j+1):
            f[h]=add(f[h],mul(point(a*Q//1000*comb(j,h)),Zp[j-h]))
    C=[(0,0)]*15
    for j in range(8):
        for h in range(8):C[j+h]=add(C[j+h],mul(f[j],f[h]))
    # bound the polynomial on [0,H] by its Bernstein coefficients
    P=[point(Q)]
    for j in range(7):P.append(mul(P[-1],point(ceil(H*Q))))
    coeff=[mul(P[j],scale2(C[2*j],pairs(2*j)))[1] for j in range(8)]
    top=max(sum(-(-coeff[j]*comb(h,j)//comb(7,j)) for j in range(h+1)) for h in range(8))
    return top+sum(-(-max(abs(a),abs(b))*E[j]//Q) for j,(a,b) in enumerate(C))+3*Q//10**11
price=F(987,100)/w**2*(1+9*F(1,625))/(1+F(1,625))
lower=1/(N*F(1338196,10**9)+price)

result=max((bound(i),i) for i in range(4000))
print('stored upper billionths',1+result[0]*10**9//Q,'cell',result[1])

assert result[0]<Q*88795//10**7
assert 2*14109+71782==100000 and 2*14112+N==100000
# F(e) between .000324 and .00032401
def cheb(n,x):
    a,b=F(1),x
    for i in range(n):a,b=b,2*x*b-a
    return a
p0=F(324,10**6);p1=F(32401,10**8)
assert cheb(10,1-2*p0)>cheb(9,1-2*eps)>cheb(10,1-2*p1)
power=F(95,100)
assert power*(1-eta*p0)**14112<F(1,100)
assert power*(1-p1)**14050>F(1,100)
uses=N+2*14112-2*power*14050/eta
def direct(n):return 1/(n*F(1338196,10**9)+price)
fixed=direct(71782)
adaptive=direct(uses)
mix=power*F(88795,10**7)+(1-power)*F(6667,10**6)
print('signal use upper',ceil(uses),'fixed direct lower billionths',fixed*10**9//1)
print('adaptive direct lower billionths',adaptive*10**9//1,'mixed stored upper billionths',ceil(mix*10**9))
assert mix<adaptive and F(88795,10**7)<fixed
