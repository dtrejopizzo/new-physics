from fractions import Fraction as F
A,B=F(65,66),F(67,840)
al,au=F(152,1000),F(157,1000)
bl,bu=B*(F(1,3)-F(48,5000))*7/44,B*50/(3*314)
c2=A*B*(1-F(64,1000)*3/5)**2/(3*F(22,7))**2
t=F(1,2)
theta=F(1,10)
lam=F(1003,1000)
e=F(1,10)
eta=F(94,100)
h=(1-2*e)*eta
V=(lam**2-1)*t*t*(au-bl)**2/c2
assert V<(F(2,5)-lam*theta)**2
print("variance upper millionths",1+int(V*10**6))
for S in (al+bl,au+bu):
 ep=e+h*t*S*(1-1/lam)
 etap=h/lam/(1-2*ep)
 assert F(9,100)<ep<F(11,100) and F(9,10)<etap<F(97,100)
 assert ep+(1-2*ep)*etap*t*S==e+h*t*S
 assert (1-2*ep)*etap*lam==h
 print("flip and efficiency floor ppm",int(ep*10**6),int(etap*10**6))
# 40000 per sign, 20000 rotated. Z=mu0-(mu+ + mu-)/2.
z=F(78,100)*F(9,10)*F(45,100)*(al-bu)
assert z>F(46,1000)
# slope ratio MSE using denominator clipped below, numerator difference scaled
fac2=(au-bl)**2/(4*c2)
rho=F(8,9)
# linear numerator for unprojected ratio, use fallback with projected Z via triangle
from math import isqrt
def root(x):return F(isqrt(x*10**24//1)+1,10**12)
risk=(root(fac2/F(80000))+rho*root(F(1,80000)+F(1,320000)))**2/z**2
print("relative slope MSE upper millionths",1+int(10**6*risk))
