from fractions import Fraction as F
N=100000
q=F(9702,10000)
a=F(17,100)
m=1500
n=N-m
d0=(1-F(95,100)*F(99,100)*F(399,400))/400
miss=F(106,100)*d0
assert miss<F(165,10**6)
def inv(k,p):
    r=1/(k*q*q*p)
    return r+3*r*r
w=F(914,1000)
P=F(498,1000)
assert F(915,1000)-miss>w and F(4982,10000)-miss>P
assert 2*miss/w<F(37,10**5)
assert 2*miss/P<F(67,10**5)
def upper(h):
    V=1-h+F(2,3)*(F(7,10)*F(31,1000)+F(25,100)*F(1,1000))+F(5,10**4)
    t=F(992,1000)
    var=V*(1+2/t**2)*inv(n,w)
    varl=F(16,10)**2*inv(m,1)*F(126,1000)
    L=(F(778,1000)**2+varl)*F(85,100)*inv(n,a*P)+varl*F(146,1000)**2
    err=F(450,10**6)+F(6,1000)/5+F(778,1000)*(F(19,1000)/5+F(7,10)/750+F(25,10000)+F(67,10**5))
    bias=(F(8,1000)/t)**2+(L+err**2)/t
    return 2*N*var+4500*bias+F(1,10**9)
u=F(855,10000)
assert 4*F(775,1000)*(u-F(75,1000)**2/u)<F(1,16)
assert F(4,100)*(F(53,100)**2+(1-a)/2)/F(915,1000)<F(31,1000)
assert F(83,100)*F(2,100)*F(1,5)/4/F(915,1000)<F(1,1000)
assert F(99,100)*F(1,1)-F(534,1000)*F(2,100)>F(97,100)
assert (1-F(534,1000)*F(2,100))*F(995,1000)-F(37,10**5)>F(984,1000)
assert F(686,1000)*3/2-F(35,100)==F(679,1000)
assert F(684,1000)-F(679,1000)*F(98,100)<F(19,1000)
z=2*F(53,47)*d0+F(53,47)**2/400**2
assert z<F(36,100000)
assert 764500+235500*z<764585 and 775000*(1-z)>774720
def testpower(n):
    A,B=764585,774720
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
