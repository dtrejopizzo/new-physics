from fractions import Fraction as F
from math import isqrt

def up(x):
    n = 10**14
    return F(isqrt(int(x*n*n))+1,n)

def tail(p):
    q=F(105,1000)
    r=q*(1-p)/(p*(1-q))
    return ((1-p+p*r)**200/r**21)**200

def ppm(x):
    return int(10**6*x)+1

Q=F('.11')
H=F('.10')
assert tail(Q)<F('.05')
print('pilot type I and miss upper ppm',ppm(tail(Q)),ppm(tail(H)))
g=F('.099')
def expneg(x):
    return 1/sum(x**k/factorial(k) for k in range(30))
from math import factorial,comb
def angle(n,r,v,a):
    t=r*(a-a**3/6)
    return 2*expneg(n*t*t/(2*(v+(1+r)*t/3)))
def lower(n,k,p):
    a,b=p.numerator,p.denominator-p.numerator
    t=b**n
    s=t
    for i in range(k):
        t=t*(n-i)*a//((i+1)*b)
        s+=t
    return F(s,(a+b)**n)
def upper(n,k,p):
    return 1-lower(n,k-1,p)
a=F('.36')
ref=angle(10000,g,H,F('.13'))
rot=angle(9000,g*g,H*H,a)
N=62000
M=500
threshold=next(i for i in range(376,420) if upper(M,i,F(3,4))<=F('.05'))
s=(1+2*(1-a*a/2))/(3*up(F(2)))
m=g*g*s
p=(1+m/(H*H))/2
local=lower(M,threshold-1,p)
short=expneg((N*g*g-M)**2/(2*N*g*g))
k=F('.16')
b=Q*Q*up(F(1,8))
u,v=up(1/(1+k)),up(1/(1-k))
w=up(1+k*b)*(1+H*H*((u+v)/2-1)+m*(u-v)/2)
assert 0<w<1 and u<v and u+v>2
gauss=up(F(20))/(1+62*(1-w))**1000
print('required positives',threshold,'of',M)
miss=[ppm(x) for x in (tail(H),ref,rot,short,local,gauss)]
print('miss ppm gate reference alignment count local Gaussian',miss)
print('joint lower ppm',10**6-sum(miss))
# Two-point obstruction for a fixed product reference, even with flag readout
e=F('.000768')
x=F('.13')
c=1-x*x/2+x**4/24-x**6/720
base=(1-H+H*c*c)**100
n=next(i for i in range(1,60) if base**i<=4*e)
assert base**(n-1)>4*e
print('excluded reference counts through',100*(n-1))
