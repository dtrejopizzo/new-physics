from fractions import Fraction as F
T=10**14
H=4*T
w=F(1,8388608)
b=F(4,10**8)
# k' >= .8, H k'-T >= 2T, |x| <= 4D
assert H*F(4,5)-T>=2*T
assert F(2*1520**2,3)/(w*2*T)**3<b*b
# |r'|,|r''| in energy coordinates, k>=27
rp=F(64,59**2)*F(5,4)
rpp=F(64,59**2)*F(1,10)+F(128,59**3)*F(5,4)**2
assert rp<F(1,40) and rpp<F(1,100)
assert F(3,2)*F(1,10)+F(5,4)*rpp+2*rp*F(1,10)<2
# all band and signal-only reflectance
assert F(27**2,64)<12 and F(36**2,64)>20
assert F(5,59)**2<F(72,10000)
# |u|<=1/16 => |k-32|=64|u|/(k+32)
assert F(319,10)**2<64*(16-F(1,16))
r=F(4,1)/F(639,10)**2
assert r*r<F(1,10**6)
assert r*r/F(1999,1000)<F(5,10**7)
print('full reflectance upper',F(25,59**2))
print('signal reflectance upper',r*r)
print('switch-on error per rail',2*b)
