from fractions import Fraction as F
N=100000
q=F(9702,10000)
a=F(17,100)
m=1500
n=N-m
from math import comb
def tail(n,p,k):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))
r=F(99,100)
e=F(95,100)
h=F(1,20000)
bad=comb(8,5)*F(1,200)**5
survive=F(99,100)
common=F(4999,5000)
good=common*tail(8,r*e*r*survive,5)
site=r*r*good
loss=h/42+2*bad
rho=site**2-2*loss
miss=F(3,10**6)
assert 2*loss/rho<miss
assert 2*F(53,47)*loss/(site*(1-h/42))<F(3,10**6)
assert 764500+235500*miss<764501
assert 775000-775000*miss>774997
assert F(68,100000)+F(3,100)*max(abs(1/x-F(10944,10000)) for x in [F(915,1000),F(916,1000)])+F(10944,10000)*miss<F(9,10000)
def inv(k,p):
    r=1/(k*q*q*p*rho)
    return r+3*r*r
w=F(914,1000)
P=F(498,1000)
assert F(915,1000)-miss>w and F(4982,10000)-miss>P
assert 2*miss/w<F(123,10**6)
assert 2*miss/P<F(23,10**5)
def upper(h):
    V=1-h+F(2,3)*(F(7,10)*F(31,1000)+F(25,100)*F(1,1000))+F(17,10**5)
    t=F(992,1000)
    var=V*(1+2/t**2)*inv(n,w)
    varl=F(16,10)**2*inv(m,1)*F(126,1000)
    L=(F(779,1000)**2+varl)*F(85,100)*inv(n,a*P)+varl*F(146,1000)**2
    err=F(180,10**6)+F(6,1000)/5+F(779,1000)*(F(19,1000)/5+F(7,10)/750+F(25,10000)+F(23,10**5))
    bias=(F(8,1000)/t)**2+(L+err**2)/t
    return 2*N*var+4500*bias+F(1,10**9)
u=F(855,10000)
assert 4*F(775,1000)*(u-F(75,1000)**2/u)<F(1,16)
assert F(4,100)*(F(53,100)**2+(1-a)/2)/F(915,1000)<F(31,1000)
assert F(83,100)*F(2,100)*F(1,5)/4/F(915,1000)<F(1,1000)
assert F(99,100)*F(1,1)-F(534,1000)*F(2,100)>F(97,100)
assert (1-F(534,1000)*F(2,100))*F(995,1000)-F(123,10**6)>F(984,1000)
assert F(686,1000)*3/2-F(35,100)==F(679,1000)
assert F(684,1000)-F(679,1000)*F(98,100)<F(19,1000)
def testpower(n):
    A,B=764501,774997
    d=10**6
    budget=d**n
    a,b=A**n,B**n
    size=power=0
    j=n
    while 10000*(size+a)<=499*budget:
        size+=a
        power+=b
        a=a*j*(d-A)//((n-j+1)*A)
        b=b*j*(d-B)//((n-j+1)*B)
        j-=1
    return j,F(10000*power*a+(499*budget-10000*size)*b,10000*budget*a)
mu=N*rho*q*q*F(47,100)**2
assert (mu-19200)**2/(2*mu)>9 and F(27,10)**9>7000
j,p=testpower(19200)
p-=F(1,7000)
print("boundary and power floor millionths",j,int(p*10**6))
risk=upper(F(686,1000))

pi0=comb(8,5)*F(2,100)**5+h/42
pi1=F(68,10000)*r*common*tail(8,e*r*survive,5)
skip_size=comb(m,2)*pi0**2
skip_power=1-(1-pi1)**m-m*pi1*(1-pi1)**(m-1)
switch_size=4*N*bad
z=F(47,100)*h*F(40,42)*(1-h)*r**2*good*tail(7,r*e*r,5)
Q=10**18
b=Q-int(z*Q)
upper_miss=Q
for _ in range(2*N):
    upper_miss=(upper_miss*b+Q-1)//Q
switch_power=1-F(upper_miss,Q)
tv=F(11,5000000000)
size=skip_size+switch_size+F(499,10000)+tv
joint=p+skip_power+switch_power-2-tv
risk+=18000*tv
print('retention, skip, switch, joint lower millionths',*[int(x*10**6) for x in [rho,skip_power,switch_power,joint]])
print('family size and scaled risk upper millionths',int(size*10**6)+1,int(risk*10**6)+1)
assert size<F(5,100) and joint>F(95,100)
assert risk<F(3326019,10**6) and m*q*q*rho>1350
from itertools import permutations
for j in range(3):
    for k in range(3):
        if j==k:continue
        # A fixed cyclic physical routing fault after uniform permutation.
        assert sum((perm[j]+1)%3==perm[k] for perm in permutations(range(3)))==3
print("pointers, rail opportunities",2*N*(8+7),6*N*(8+7))
# Asymptotic size .05, exposure 5, late duration 1/42.
# Bound exp(-x) by consecutive Taylor partial sums after range reduction.
def limits(x):
    t=x/8
    term=total=F(1)
    for i in range(1,15):
        term*=-t/i
        total+=term
    assert 0<total-term<total and 0<=t<=1
    return (total-term)**8,total**8
for keep,leak in [(0,0),(F(1,2),0),(1,0),(0,F(1,2)),(0,1)]:
    fraction=1-(1-keep)*F(41,42)*(1-leak)
    lo,hi=limits(5*fraction)
    print('keep, support leakage, limiting power millionths', keep,leak,
          int((1-F(95,100)*hi)*10**6),int((1-F(95,100)*lo)*10**6)+1)
