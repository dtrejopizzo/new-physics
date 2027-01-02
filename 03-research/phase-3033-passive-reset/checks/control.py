from fractions import Fraction as F
from math import factorial
p=F('3.14')
pi=F(22,7)
e=F(1602176634,10**28)
time=10*2*pi*e/(F(662607015,10**42)*10**12)
u=e*10**15
base=(24*64+55000*F(64,63))/100000
w=F('.541')
nu=F('.006')
assert 108000>4*pi*(1+w/nu)**2
z=nu/(1-nu)
q=1/sum((p/2)**j/factorial(j) for j in range(14))
for pitch,M,shape in [(0,F(6),F(1,4)+1/p),(2,1+4*q/(1-q*q),F(1))]:
    for f in (F(1),F('1.5')):
        assert f*z<1
        R=f*(1+z)/(1-f*z)
        loss=time*w/153*u*M/F('.2')*R*shape
        s=1-loss
        ratio=base/s**2
        print('pitch',pitch,'fugacity multiplier',f,'density factor ppm below',R*10**6//1+1,'s ppm above',s*10**6//1,'ratio ppm below',ratio*10**6//1+1)
        assert s>0 and ratio<1
