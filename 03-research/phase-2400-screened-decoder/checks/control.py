from fractions import Fraction as F
from math import factorial
def tail(t):
    return 1/sum(t**k/factorial(k) for k in range(65))
for j in range(4):
    s=[(-1)**((k==3)+(k==j)) for k in range(4)]
    assert all(s[k]==s[2*(k//2)]*s[k%2]*s[0] for k in range(4))
a,b=F(3,5),F(4,5)
assert a*a+b*b==1
assert (2-2*a)/4==1-((1+a)**2+b*b)/4
pi,L=F(22,7),F('.00046')
assert F('1.01')*(1-F(18,128)**2)>=F('.99')
assert 20+4*pi*pi+pi*F(3,4)+3*pi*F(3,8)+2*pi*F('1.01')*(F(3,8)+F(2,128))<70
e=6*pi*pi*(F('.01')**2+2*L*L)+96*pi*L*L+64*F('.000005')
u=1-F('.15')**2
assert e<F('.0064') and F('2.646')*u*u-2*e>F('2.51')
assert F('.163')*u*u+F('3.415')*e<F('.178')
assert (F(384,15000)+F('.178')**2)/F('2.25')+8*tail(F(3750)/(192+F(28,3)))<F('.026')
assert tail(4500*F('.25')**2/32)+tail(F(25))<F('.00016')
assert 6*(15000+1600)==99600
print('score error upper',e,'risk < .026 and each local error < .00016')
