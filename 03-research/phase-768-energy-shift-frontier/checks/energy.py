from fractions import Fraction as F
pi=F(22,7)
A=pi/F('.68')
s=F('.734')
gap=1000
M=100000
budget=12*M
def certificate(t):
    peak=2*A/t
    slew=8*pi*A/t**2
    bias=4*s*s*A*A/(gap*t**2)
    change=32*pi*s*s*A*A/(gap*t**3)
    u=t/F(600)
    k=t/F(240000)
    slack=F('.08')-u
    cost=2*budget*k**3/(9*slack**2)
    floor=F('.000115')-F('.32')*cost
    assert gap*t>=10000 and peak<1 and slew<F('1.2')
    assert bias<F('.0005') and change<F('.0012')
    assert u+6*k<F('.08') and floor>F('.00011')
    for x in [t,peak,slew,bias,change,cost,floor]:
        print(x*10**12//1,x*10**12//1+1)
for t in (10,12):certificate(F(t))
assert 6+F(50*8,gap)<12
n=1300
assert F(12,600)+F(12*n,240000)>F('.08')
mix=F(1,2000)
excess=n*(n+1)*(2*n+1)//6-n
print('mixture kinetic cost',6*M+mix*excess)
assert 6*M+mix*excess<budget
