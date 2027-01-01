from fractions import Fraction as F
from math import factorial,comb
def tail(x):
    assert x>=0
    return 1/sum(x**j/factorial(j) for j in range(100))
def ceil(x):return -(-x.numerator//x.denominator)
pilot,k,n=49240,50760,2950
assert pilot+k==100000
q=F(85,100)
v=F(89,100)*F(96,100)
lam=F(89,100)*F(99,100)
g=F(89,100)*v
A,R,u=F(2,1000),F(1,1000),F(1,100)
eta=F(18,1000)
a=F(95,96)
e=F(16,100)
mu=pilot*q*(F(1,2)-eta)/6
b=u/2+A*A/2+R
margin=g*((a*(e-e**3/6)/2-eta)/(F(1,2)+eta)-b)
assert mu>n and margin>0
fail=12*tail((mu-n)**2/(2*mu))+12*tail(n*margin**2/2)
def coslo(x):return 1-x*x/2
single=coslo(e+u/2)*coslo(u/2)*(1-A*A/2)-R
pair=coslo(2*e+u)*coslo(u/2)**2*(1-2*A*A)-u*A-R
base=(v*a*single+a*a*pair)/2-F(1,1000)
root=F(1414213,1000000)
assert root**2<2
def upper_tail(p,j):
    if j<=k*p:return F(1)
    x,y=p.numerator,p.denominator
    den=y**k
    mass=comb(k,j)*x**j*(y-x)**(k-j)
    return F(mass*10**16//den+1,10**16)/(1-F(k-j,j+1)*p/(1-p))
wins=38350
print('pilot fail upper ppm',ceil(fail*10**6),'contrast lower ppm',int(lam*base*10**6))
for eff in (F(98,100),F(99,100),F(1)):
    win=F(1,2)+(root*eff**2*lam*base+(1-eff)**2)/4
    total=q*win+(1-q)*F(3,4)
    miss=min(1,fail+upper_tail(1-F(int(total*10**6),10**6),k-wins+1))
    print('eff',eff,'win lower ppm',int(total*10**6),'miss upper ppm',ceil(miss*10**6))
print('null upper ppm',ceil(upper_tail(F(3,4),wins)*10**6))
# Optimistic one-sided loss benchmark with unit lobe overlaps, no extra wait
upperroot=F(1414214,1000000)
assert upperroot**2>2
eff=F(98,100)
factor=upperroot*q*eff**2*F(89,100)*(1+v)/2+(1-eff)*(1-q*eff)
assert factor<1
print('one-sided aligned nonconstant score factor upper ppm',ceil(factor*10**6))
