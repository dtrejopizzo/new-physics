from fractions import Fraction as F
N=100000
q=F(9702,10000)
a=F(17,100)
m=1500
n=N-m
miss=F(0)
rho=(F(99,100)*F(399,400))**2
assert miss<F(7,10**6)
def inv(k,p):
    r=1/(k*q*q*p*rho)
    return r+3*r*r
w=F(914,1000)
P=F(498,1000)
assert F(915,1000)-miss>w and F(4982,10000)-miss>P
assert 2*miss/w<F(16,10**6)
assert 2*miss/(a*P)<F(17,10**5)
def upper(h):
    V=1-h+F(2,3)*(F(7,10)*F(31,1000)+F(25,100)*F(1,1000))+F(3,10**5)
    t=F(992,1000)
    var=V*(1+2/t**2)*inv(n,w)
    varl=F(16,10)**2*inv(m,1)/8
    L=(F(778,1000)**2+varl)*F(85,100)*inv(n,a*P)+varl*F(146,1000)**2
    err=F(80,10**6)+F(6,1000)/5+F(778,1000)*(F(19,1000)/5+F(7,10)/750+F(25,10000)+F(17,10**5))
    bias=(F(8,1000)/t)**2+(L+err**2)/t
    return 2*N*var+4500*bias+F(1,10**9)
u=F(855,10000)
assert 4*F(775,1000)*(u-F(75,1000)**2/u)<F(1,16)
assert F(4,100)*(F(53,100)**2+(1-a)/2)/F(915,1000)<F(31,1000)
assert F(83,100)*F(2,100)*F(1,5)/4/F(915,1000)<F(1,1000)
assert F(99,100)*F(1,1)-F(534,1000)*F(2,100)>F(97,100)
assert (1-F(534,1000)*F(2,100))*F(995,1000)-F(16,10**6)>F(984,1000)
assert F(686,1000)*3/2-F(35,100)==F(679,1000)
assert F(684,1000)-F(679,1000)*F(98,100)<F(19,1000)
def testpower(n):
    A,B=764500,775000
    d=10**6
    budget=d**n
    a,b=A**n,B**n
    size=power=0
    j=n
    while 1000*(size+a)<=49*budget:
        size+=a
        power+=b
        a=a*j*(d-A)//((n-j+1)*A)
        b=b*j*(d-B)//((n-j+1)*B)
        j-=1
    return j,F(1000*power*a+(49*budget-1000*size)*b,1000*budget*a)
mu=N*rho*q*q*F(47,100)**2
assert (mu-19500)**2/(2*mu)>12 and F(27,10)**12>140000
j,p=testpower(19500)
p-=F(1,140000)
print("boundary and power floor millionths",j,int(p*10**6))
risk=upper(F(686,1000))
selected=upper(F(7,10))/p
print("risk and selected ceiling millionths",int(risk*10**6)+1,int(selected*10**6)+1)
assert p>F(95,100) and max(risk,selected)<F(3326019,10**6)
from math import comb
s=F(399,400)
mu0=m*F(95,100)*F(99,100)*s
assert (mu0-1200)**2/(2*mu0)>15 and F(27,10)**15>10**6
p0=(1-F(99,100)*s)**2
p1=F(6704431,10**9)*s*s
def left(t):
    return sum(comb(1200,k)*t**k*(1-t)**(1200-k) for k in range(3))
size=1-left(p0)
power=1-left(p1)-F(1,10**6)
print('gate size ceiling and power floor millionths',int(size*10**6)+1,int(power*10**6))
assert size<F(1,1000) and power>F(98,100)
assert m*q*q*rho>1350
print('pointers and rail opportunities',4*N+4*m,8*N+8*m)
joint=p+power-1
assert joint>F(95,100) and upper(F(7,10))/joint<F(3326019,10**6)
print('joint power floor and conditional risk ceiling millionths',int(joint*10**6),int(upper(F(7,10))/joint*10**6)+1)
