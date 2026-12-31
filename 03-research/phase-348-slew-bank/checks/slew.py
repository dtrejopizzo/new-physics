from fractions import Fraction as F
from math import factorial
def atan(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
lo,hi=[4*sum(atan(F(1,j),m) for j in (2,3)) for m in (8,9)]
n=50000
S=F('.45')
J=F('.1')
A=F('.2')
b=(5*lo/2)**2
tail=n*(S*S+3*J*J)*9/(2*b*(9+b))
assert tail<13
roots=[hi,7*hi/4,11*hi/4,15*hi/4]
assert min(roots[1:])>3
def upper(m,order):
    return 2*F(28,n)*sum((1+x*x/9)*x**(2*order) for x in roots[:m])
assert upper(2,0)<J*J and upper(2,1)<S*S
assert upper(4,0)<A*A
print('tail below',1+int(1000*tail), 'thousandths')
print('blind energy 14, bounds in millionths squared',*[1+int(10**6*upper(m,k)) for m,k in [(2,0),(2,1),(4,0)]])
d=2
lam=F(1,16)/F('1.01161')
k=F('.005622')
a=F('.0633')
L,U=F('.99'),F('1.01')
v,V=F('.0099')/8,F('.0101')/8
R=F('.03')/8
C=323
assert R<=3*V and a*R<1 and a*(1-a*R)*L**2>lam
c=a*v/2*(1-a*R/4)
assert n*(lam*k+d*c)-13*lam>a*C
e=C-n*d*(V+V*V/(2*(1-V)))/2-225*U**2/(1-V)
assert e>25
assert sum(F(25**i,factorial(i)) for i in range(80))>10**10
print('reads',n*d,'threshold',C,'overflow exponent above',int(e))
eps=F('.001')
rho=9/(9+b)
first=n*(S*S+3*(J+eps)**2)*rho/(2*b)
second=n*eps**2*rho/2
assert first<F('3.48')**2 and second<F('.06')**2
assert F('3.54')**2<13
print('with terminal error .001 tail below 12.5316')
