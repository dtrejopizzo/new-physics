from fractions import Fraction as F
p=F(99,100)
rho=F(9,10)
t=F(8,5)
u,w=F(7,25),F(24,25)
assert u*u+w*w==1
for v in (F(96,100),F(97,100),F(98,100),F(1)):
    gain=p*(u*rho+2*v*w*t-1)/(1+t*t)
    print('retention',v,'gain lower ppm',int(gain*10**6))
    if v>=F(98,100):assert gain>F(619,1000)
x=F(619,1000)
assert x*x+x-1>0
