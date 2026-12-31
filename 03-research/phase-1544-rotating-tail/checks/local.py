from fractions import Fraction as F
from math import factorial as fac
def J(n,l):
    return sum(F((-1)**j,2**(2*j+n)*fac(j)*fac(j+n)) for j in range(l+1))
# certify positive-index correction >= -.11 on x>=6
def factor(p,a):
    return [a*x+y for x,y in zip(p+[0],[0]+p)]
p=[F(11,100)]
den=[1]
for k in range(2,11):
    c=(-1)**(k-1)*k*k*(k*k-1)*J(k-1,10 if k%2==0 else 11)
    p=factor(p,k+6)
    for i,x in enumerate(den):
        p[i]+=c*x
    den=factor(den,k+6)
assert min(p)>0
assert F(6**2*35,2**7*fac(7))*F(8,7)<F(23,10000)
assert F(1,2)-F(5,36)*F(36,35)**2>F(1,4)
assert (F(89,100)-2*F(22,7)*F(23,10000))**2/2>F(3,8)
# finite part
D=10**20
N=256
pi=F(3141592653589793238462643383279,10**30)
def at(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n+1))
assert pi<16*at(F(1,5),25)-4*at(F(1,239),6)
assert pi+F(1,10**30)>16*at(F(1,5),24)-4*at(F(1,239),7)
cs={k:(k*(-1)**max(k-1,0)*J(abs(1-k),16)*D)//1 for k in range(-20,21)}
ss=[]
for i in range(N):
    x=pi*min(i,N-i)/N
    ss.append((sum((-1)**j*x**(2*j+1)/fac(2*j+1) for j in range(15))/pi*D)//1)
def values(j):
    if j%N==0:
        k=j//N
        return cs[k],D if k==0 else -D//2 if abs(k)==1 else 0
    s=ss[j%N]*N
    return (sum(s*v//((j-N*k)*D) for k,v in cs.items()),
            s//j-s//(2*(j-N))-s//(2*(j+N)))
def pair(j):
    g,h=values(j)
    u,v=values(-j)
    return g*g+u*u,h*h+v*v
g=h=0
prev=pair(0)
tot=3*N*D**2
L=3*tot//2
# Each cumulative Simpson enclosure has absolute error below 5e-7
err=F(12*7**4,180*N**4)+F(1,10**12)
assert err<F(5,10**7)
r=F(1)
for j in range(2,6*N+1,2):
    mid,end=pair(j-1),pair(j)
    g+=prev[0]+4*mid[0]+end[0]
    r=min(r,(F(L-g,tot)-err)/(F(L-h,tot)+err))
    h+=prev[1]+4*mid[1]+end[1]
    prev=end
print('ratio lower millionths',int(r*10**6))
assert r>F(1,3)
