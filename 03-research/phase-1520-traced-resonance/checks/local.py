from fractions import Fraction as F
def exp(x):
    s=a=F(1)
    for j in range(1,31):
        a*=x/j
        s+=a
    return s,s+a*x/31/(1-x/32)
pi=F(22,7)
w=F(15,1000)
assert 7*(8*pi)**2/32<140
assert 4*F(3,2)**6+F(1,10)*F(3,2)**3<46
assert 2+F(675,100)+23*w<10
J=140*F(12,10)*((10*pi/(2*w)+2+F(19,24))/7200)**10
assert F(12,10)**2>F(600,19*24)
b=93*2*w*w/90+2*J
v=1-(pi/17)**2/2
hi=(F(112,100000)+(F(128,10)*b)**2)*exp(F(192,100))[1]/v**2
info=(1+1/(1-F(25,56)**2))/28
lo=4/(24+100000*info*(1/exp(F(16,5))[0]+(4*b)**2))
print('millionths: timing lower',int(lo*10**6),'traced upper',int(hi*10**6)+1,'b upper',int(b*10**6)+1)
assert hi<F(87,10000) and lo>F(113,10000)
assert 1200000/(8*pi)>600*79
