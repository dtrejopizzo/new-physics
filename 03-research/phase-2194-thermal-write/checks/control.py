from fractions import Fraction as F
N=100000
q=F(9702,10000)
a=F(17,100)
m=1500
n=N-m
fail=1-F(95,100)*(1-F(1,100))
rho=(F(99,100)**2*(1-fail**3))**2
loss=F(1,20000)
rho-=F(106,100)*loss
miss=F(56,10**6)
assert F(106,100)*loss/rho<miss
assert 2*F(53,47)*loss/(F(979,1000)*(1-loss))<F(116,10**6)
assert F(764500)+235500*F(116,10**6)<764528
assert F(775000)-775000*F(116,10**6)>774910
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
    A,B=764528,774910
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
assert (mu-19000)**2/(2*mu)>12 and F(27,10)**12>140000
j,p=testpower(19000)
p-=F(1,140000)
print("boundary and power floor millionths",j,int(p*10**6))
risk=upper(F(686,1000))
selected=upper(F(7,10))/p
print("risk and selected ceiling millionths",int(risk*10**6)+1,int(selected*10**6)+1)
assert p>F(95,100) and risk<F(3326019,10**6)
from math import comb
pi0=F(1,100)**3+F(53,100)*loss
pi1=F(68,10000)*F(99,100)*F(95,100)**3
size=comb(m,2)*pi0**2
power=1-(1-pi1)**m-m*pi1*(1-pi1)**(m-1)
joint=power+p-1
print('skip size ceiling billionths, power floor millionths',int(size*10**9)+1,int(power*10**6))
print('joint power floor millionths',int(joint*10**6))
print('pair retention floor millionths',int(rho*10**6))
print('endpoint conditional on both ceiling millionths',int(upper(F(7,10))/joint*10**6)+1)
assert joint>F(95,100) and size<F(1,1000) and m*q*q*rho>1350
assert risk+F(4,100000)<F(3326019,10**6)
print('pointers and rail opportunities',6*N,18*N)
tv=F(11,5000000000)
assert size+F(49,1000)+tv<F(5,100)
assert joint-tv>F(95,100)
print("after capture size ceiling, joint power floor, risk ceiling millionths",
      int((size+F(49,1000)+tv)*10**6)+1,int((joint-tv)*10**6),
      int((risk+18000*tv)*10**6)+1)
assert F(99,100)**2*(1-fail**3)>F(979,1000)
assert F(16,10)*(F(53,100)+miss)-F(7,100)<F(779,1000)
# Exact integrals of (sin^2 a cos^2 a)^j with normalized area measure
y1=F(1,8)
y2=F(3,128)
Bmin=(y1-y2)/2
Cmin=y2/2
flux=(1/Bmin+1/Cmin)/2
assert flux<53 and 1+2*flux<107
for L in (F(1,2000),F(3,2000)):
    lower=F(99,100)*(F(47,100)-L)
    assert lower>F(46,100)
    rem=L**2+2*(1+L)*L/F(46,100)
    gap=(1-L)/107-rem
    assert gap>0
    print("rate cap, inverse Lipschitz ceiling",L,int(1/gap)+1)
# A zero rate cannot be uniformly tested against thermal rates down to zero.
h=F(1,50000)
assert F(1,2)+h<F(53,100)
Q=10**18
base=int((1-F(53,100)*h)*Q)
overlap=Q
for _ in range(2*N):
    overlap=overlap*base//Q
print("matched path floor millionths",overlap*10**6//Q)
assert 10*overlap>Q
