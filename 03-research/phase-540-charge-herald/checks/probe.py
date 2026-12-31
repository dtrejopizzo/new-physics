from fractions import Fraction as F
pi=F(22,7)
L=500000000000
w=F(1,8388608)
P=2*pi*4096*256
assert P<L and F(32,3)*pi/(w*(L-P))**3<F(41,10**8)**2
assert F(1,100)+F(5,9)<1
e=pi*(F(41,10**8)+F(1,L))
angle=F(1,1000)
amp=(1-angle**2/2)**4
good=F(71,100)*(amp-e)**2
false=F(29,100)*angle**2/good
dist=2*e/(amp-e)+false
assert good>F(7,10)
assert dist<F(4,10**6)
E=F(638,10**6)+dist
assert 1+2*E<F(10013,10000) and F(1,2)+E<F(501,1000)
rho=pi*pi/(3*64*30)
far=2*rho+(F(14,4096)*20)**2+F(4,3*256)/F(47,100)
near=F(494776,10**6)
assert 1-far-E>F(978,1000)
assert (1+near-far)/2-E>F(735,1000)
assert near-E>F(492,1000)
for key,val in [('amplitude error',e),('admission lower',good),('false upper',false),('distance upper',dist)]:
    print(key,int(val*10**9),'ppb floored')
