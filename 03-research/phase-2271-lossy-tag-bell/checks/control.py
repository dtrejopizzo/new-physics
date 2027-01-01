from fractions import Fraction as F
from math import factorial
def tail(x):
    assert x>=0
    return 1/sum(x**j/factorial(j) for j in range(100))
def ceil(x):return -(-x.numerator//x.denominator)
pilot,run,n,k=49240,50760,6000,26000
assert pilot+run==100000
q,g,a,lam=F(85,100),F(43,100),F(23,24),F(89,100)
v=lam*F(96,100)
mu=pilot*q*F(994,1000)/6
b=F(5,1000)+F(1733,1000)*F(3,1000)
e=F(14,100)
assert F(1733,1000)**2>3
margin=g*(a*(e-e**3/6)-F(6,1000)-b)
assert margin>0 and mu>n
fail=6*tail((mu-n)**2/(2*mu))+6*tail(n*margin**2/2)
D=1+3*a*a
m=run*q*D/6
assert m>k
short=tail((m-k)**2/(2*m))
c1=v*(1-e*e/2)
c2=1-2*e*e
assert c1<c2
# Direct contact bounds
u=F(10,1000)
A=F(2,1000)
R=F(1,1000)
err1=u/2+A*A/2+R
err2=u+2*A+u*A+R
assert err1<err2
base=c2*(1-2*(1-a)**2/D)-(c2-c1)/(1+a*a)-err2
root=F(1414213,1000000)
assert root**2<2<(root+F(1,1000000))**2
from math import comb
def upper_tail(p,j):
    # binomial mass times geometric upper bound on the remaining tail
    if j<=k*p:return F(1)
    x,y=p.numerator,p.denominator
    den=y**k
    mass=comb(k,j)*x**j*(y-x)**(k-j)
    return F(mass*10**16//den+1,10**16)/(1-F(k-j,j+1)*p/(1-p))
wins=19700
print('pilot failure upper ppm',ceil(fail*10**6),'base lower ppm',int(base*10**6))
for eta in (F(95,100),F(97,100),F(98,100),F(99,100),F(1)):
    t=F(1,100)
    contrast=lam*(1-t)*base
    win=F(1,2)+(root*eta**2*contrast+(1-eta)**2)/4
    miss=min(1,fail+short+upper_tail(1-F(int(win*10**6),10**6),k-wins+1))
    print('efficiency',eta,'win lower ppm',int(win*10**6),'miss upper ppm',ceil(miss*10**6))
print('null upper ppm',ceil(upper_tail(F(3,4),wins)*10**6))
ideal=(1+v)/2
for eta in (F(92,100),F(93,100)):
    lo=root*eta**2*lam*ideal+(1-eta)**2
    hi=(root+F(1,1000000))*eta**2*lam*ideal+(1-eta)**2
    assert (hi<1 if eta==F(92,100) else lo>1)
print('aligned zero extra wait threshold strictly between .92 and .93')
