from fractions import Fraction as F
pi=F(22,7)
kb=F(1380649,10**29)
ev=F(1602176634,10**28)
planck=F(662607015,10**42)
beta=F(6,10**11)
cap=F(1,10)
E=4*beta*cap
theta=kb*F(3,100)/(E*ev)
unit=planck/(2*pi*E*ev)
assert theta>107700 and unit>F(274,10**7)
assert theta>4*pi*92**2
nu=F(541,1000)/91
assert 4*nu<F(155,1000)**2
assert F(997,1000)**4*F(98,100)**8<2*F(65,100)**2
assert F(707,1000)**2<F(1,2)
print("E0 cap eV",E,"theta above",theta//1,"time unit lower ns",unit*10**9//1)
print("occupation below ppm",nu*10**6//1+1)
delta=F(576,10**6)
def envelope(i):
    l,h=F(i,10000),F(i+1,10000)
    d=F(707,1000)*max(0,l*l-delta)
    g=F(65,100)*min(1,(h+F(155,1000))**2+delta)
    info=27500*g*g/(1-2*g*g)
    upper=2/(2+50000*d*d)
    lower=2/(info+2*pi*pi)
    return upper/lower
bound=max(envelope(i) for i in range(10000))
print("ratio below",bound*1000//1+1,"/1000")
assert bound<F(20466,1000)
