from fractions import Fraction as F
from math import factorial
def exp(x):
    s=a=F(1)
    for j in range(1,31):
        a*=x/j
        s+=a
    return s,s+a*x/31/(1-x/32)
pi=F(22,7)
w=F(15,1000)
J=141*F(12,10)*((10*pi/(2*w)+2+F(19,24))/7200)**10
v=1-(pi/17)**2/2
mass=F(16,5)
a=F(7,10)
moment=sum(j**2*(mass*a)**j/factorial(j) for j in range(15))/exp(mass)[0]+225*a**15*mass**15/factorial(15)/exp(mass)[0]/(1-mass/16)
moment*=exp(F(96,100))[1]
info=(1+1/(1-F(25,56)**2))/28
for shift,area in [(F(1,1000),F(1,100)),(F(2,1000),F(2,100))]:
    s=shift**2+2*w*w/90
    r=F(5,1000) if shift==F(1,1000) else F(11,1000)
    assert r*r>=(F(9,4)*(exp(F(9,4)*area/12)[1]-1))**2
    rms=F(25,10000) if shift==F(1,1000) else F(3,1000)
    assert rms*rms>=s
    e2=(F(92,10)*rms+r)**2+4*J
    hi=F(112,100000)*exp(F(192,100))[1]/v**2+(2*e2*moment)**2
    lo=4/(24+100000*info*(1/exp(mass)[0]+4*e2))
    print('millionths: squared distance',int(e2*10**6)+1,'moment',int(moment*1000)+1,'timing lower',int(lo*10**6),'marked upper',1+int(hi*10**6))
assert moment<F(7258,1000)
assert e2<F(1493,10**6) and hi<F(8378,10**6) and lo>F(10016,10**6)
