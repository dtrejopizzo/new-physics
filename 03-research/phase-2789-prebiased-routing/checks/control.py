from fractions import Fraction as F
pi=F(22,7)
T=F(2172,1000)
D=F(191,1000)
assert F(7,2)*T/40<D
assert 2*pi*T*F(92,10000)<F(126,1000)
assert 2*pi*T*F(285,10000)<F(39,100)
l=F(65,10**7)
q=F(1,100)
assert 3*578**2>10**6 and 2*708**2>10**6
for h,threshold in [(F(126,1000),5292),(F(39,100),2047)]:
    a=l/q+D*q*q+h*q+D*F(578,1000)+h*F(708,1000)
    distance=F(112,1000)*a*a+2*a*l+l*l
    risk=1/(23800*distance+(pi/F(35,100))**2)
    assert risk>F(threshold,10**6)
    print('mixing',h,'row norm upper',a,'risk millionths lower',int(10**6*risk))
assert 1-12/F(7,2)**2==F(1,49)
assert F(615,10)/F(7,2)<18
assert F(213,100)*F(17,10**5)<F(7,10000)
