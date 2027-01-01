from fractions import Fraction as F
from math import factorial,comb
def tail(x):
    assert x>=0
    return 1/sum(x**j/factorial(j) for j in range(100))
def ceil(x):return -(-x.numerator//x.denominator)
pilot,k,n=49240,44760,2950
assert pilot+k+6000==100000
q=F(85,100)
v=F(89,100)*F(96,100)
lam=F(89,100)*F(99,100)
g=F(89,100)*v
A,R,u=F(2,1000),F(1,1000),F(1,100)
eta=F(18,1000)
a=F(95,96)
e=F(155,1000)
b=u/2+A*A/2+R
margin=g*((a*(e-e**3/6)/2-eta)/(F(1,2)+eta)-b)
def coslo(x):return 1-x*x/2
single=coslo(e+u/2)*coslo(u/2)*(1-A*A/2)-R
pair=coslo(2*e+u)*coslo(u/2)**2*(1-2*A*A)-u*A-R
base=(v*a*single+a*a*pair-(1-a*a))/2-F(1,1000)
root=F(1414213,1000000)
assert root**2<2
def upper_tail(p,j,k=k):
    if j<=k*p:return F(1)
    x,y=p.numerator,p.denominator
    den=y**k
    mass=comb(k,j)*x**j*(y-x)**(k-j)
    return F(mass*10**16//den+1,10**16)/(1-F(k-j,j+1)*p/(1-p))
from math import isqrt
def up(x):
    return F(isqrt(int(x*10**28))+1,10**14)
wins=33812
d=F(5,1000)
mu=pilot*(q-d)*(F(1,2)-eta)/6
assert mu>n and margin>0
fail=12*tail((mu-n)**2/(2*mu))+12*tail(n*margin**2/2)
def cdf(n,p,r):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(r+1))
bad=F(45,10000)
good=F(6,10000)
false=cdf(5600,bad,10)
reject=1-cdf(5600,good,10)+tail(F(340**2,2*5940))
print('false pass and good rejection upper ppm',ceil(false*10**6),ceil(reject*10**6))
width=F(1,3000)
dev=F(1,128)+(1+2*e)*up(width/6)
cost=(up(2*bad)+up(F(2))*dev)**2
delay=F(1,20000)
timing=2*(3*F(22,7)+6)*delay
print('mode and timing penalty upper ppm',ceil(cost*10**6),ceil(timing*10**6))
for p in (F(99,100),F(995,1000),F(1)):
    contrast=lam*(base-(up(2*good)+up(F(2))*dev)**2-timing)
    both=(q-d)*p*p
    neither=1-q+(q-d)*(1-p)**2+d*(1-p)
    win=F(1,2)+(root*both*contrast+neither)/4
    miss=min(1,fail+reject+upper_tail(1-F(int(win*10**6),10**6),k-wins+1))
    print('eff',p,'win floor ppm',int(win*10**6),'miss upper ppm',ceil(miss*10**6))
print('null upper ppm',ceil(upper_tail(F(3,4),wins)*10**6))
assert F(1,3)-2/F(22,7)**2<F(1,6)
print('pilot fail ppm',ceil(fail*10**6))
for err in (bad,good):
    wc=(up(2*err)+up(F(2))*dev)**2
    certified=lam*(base-wc-timing)
    print('error',err,'mode cost upper ppm',ceil(wc*10**6))
    for p in (F(99,100),F(995,1000)):
        win=F(1,2)+(root*(q-d)*p*p*certified+1-q+(q-d)*(1-p)**2+d*(1-p))/4
        print('eff',p,'win floor ppm',int(win*10**6),'Bell tail ppm',ceil(upper_tail(1-F(int(win*10**6),10**6),k-wins+1)*10**6))
