from fractions import Fraction as F
N=100000
q=F(9702,10000)
a=F(17,100)
m=1500
n=N-m
g=1-F(3999,4000)*F(399,400)
d0=(1-F(95,100)*F(99,100)*F(399,400))*g+F(1,100000)
miss=F(106,100)*d0
assert miss<F(192,10**6)
def inv(k,p):
    r=1/(k*q*q*p)
    return r+3*r*r
w=F(914,1000)
P=F(4979,10000)
assert F(915,1000)-miss>w and F(4982,10000)-miss>P
assert 2*miss/w<F(42,10**5)
assert 2*miss/P<F(85,10**5)
def upper(h):
    V=1-h+F(2,3)*(F(7,10)*F(31,1000)+F(25,100)*F(1,1000))+F(62,10**5)
    t=F(992,1000)
    var=V*(1+2/t**2)*inv(n,w)
    varl=F(16,10)**2*inv(m,1)*F(126,1000)
    L=(F(778,1000)**2+varl)*F(85,100)*inv(n,a*P)+varl*F(146,1000)**2
    err=F(520,10**6)+F(6,1000)/5+F(778,1000)*(F(19,1000)/5+F(7,10)/750+F(25,10000)+F(85,10**5))
    bias=(F(8,1000)/t)**2+(L+err**2)/t
    return 2*N*var+4500*bias+F(1,10**9)
u=F(855,10000)
assert 4*F(775,1000)*(u-F(75,1000)**2/u)<F(1,16)
assert F(4,100)*(F(53,100)**2+(1-a)/2)/F(915,1000)<F(31,1000)
assert F(83,100)*F(2,100)*F(1,5)/4/F(915,1000)<F(1,1000)
assert F(99,100)*F(1,1)-F(533,1000)*F(2,100)>F(97,100)
assert (1-F(533,1000)*F(19934,1000000))*F(995,1000)-F(42,10**5)>F(984,1000)
assert F(686,1000)*3/2-F(35,100)==F(679,1000)
assert F(684,1000)-F(679,1000)*F(98,100)<F(19,1000)
z=2*F(53,47)*d0+F(53,47)**2*g**2
assert z<F(46,100000)
assert 764500+235500*z<764609 and 775000*(1-z)>774643
def testpower(n):
    A,B=764609,774643
    d=10**6
    budget=d**n
    a,b=A**n,B**n
    size=power=0
    j=n
    while 20*(size+a)<=budget:
        size+=a
        power+=b
        a=a*j*(d-A)//((n-j+1)*A)
        b=b*j*(d-B)//((n-j+1)*B)
        j-=1
    return j,F(20*power*a+(budget-20*size)*b,20*budget*a)
mu=N*q*q*F(47,100)**2
assert (mu-20200)**2/(2*mu)>8 and F(27,10)**8>2800
j,p=testpower(20200)
p-=F(1,2800)
print("boundary and power floor millionths",j,int(p*10**6))
risk=upper(F(686,1000))
selected=upper(F(7,10))/p
print("risk and selected ceiling millionths",int(risk*10**6)+1,int(selected*10**6)+1)
assert p>F(95,100) and max(risk,selected)<F(3326019,10**6)
from math import isqrt
from itertools import product
Q=10**18
c=F(isqrt(97*Q*Q//100),Q)
def loss(x):return 47*(1-x)/(106*x)
for x in (c,c+F(1,Q)):
    l=loss(x)
    t=1-l
    tau=l-F(1,10000)
    assert F(6704431,10**9)<tau<F(6704432,10**9)
    assert tau>F(99,100)**2*l/(t+t*t)
print("critical covariance billionths",6704431,6704432)
def rootspan(a,b,w,tau):
    def f(t):return tau*t*t+w*t-a*b
    i,j=0,Q
    while j-i>1:
        mid=(i+j)//2
        if f(F(mid,Q))>=0:j=mid
        else:i=mid
    return F(i,Q),F(j,Q)
count=0
for i,j,k in product((0,1,10,50),repeat=3):
    a,b,tau=1-F(i,1000),1-F(j,1000),F(k,1000)
    w=min(a,b,a*b+tau)
    lo,hi=rootspan(a,b,w,tau)
    t=max(a+b-w,hi)
    assert max(a,b)<=t<=1 and abs(w*t-a*b)<=tau*t*t
    for u in (1,t,(1+t)/2):
        masses=[w,a-w,b-w,u-a-b+w]
        assert min(masses)>=0 and sum(masses)==u
        assert abs(w*u-a*b)<=tau*u*u
    count+=1
print("endpoint and intermediate tables",count)
assert 1-F(1,5)**2/2+F(1,5)**4/24-F(1,5)**6/720>1-F(19934,10**6)
assert F(3,100)/F(915,1000)<F(33,1000)
assert F(68,100000)+F(3,100)*max(abs(1/x-F(10944,10000)) for x in [F(915,1000),F(916,1000)])+F(10944,10000)*F(53,100)*d0<F(9,10000)
