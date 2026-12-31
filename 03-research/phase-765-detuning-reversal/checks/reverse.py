from fractions import Fraction as F
pi=F(22,7)
A=pi/F('.68')
d=F('.08')
r=F('.00002')
off=F('.734')*(4*A+(2*A+d)*A)/100000
delta=off+2*r*A+d*d/8
eps=delta**2
eta=1-(1-eps)**12
eff=F('.11')+F('.02')+40*12*(F('.00001')+eta)
floor=4/(100000*eff*(1+1/(1-2*F('.2')**2))+2*pi**2/F('.2')**2)
miss=(F('.00252')+delta)**2
m=50000*(1-F('.89')**6)*(1-miss)
risk=2*(1/m+3/m**2+F('1e-10')+(F('.003080')+2*miss)**2)
for x in (off,delta,eps,eta,eff,floor,risk):
    print(x*10**9//1,x*10**9//1+1)
assert floor>F('.000120') and risk<F('.000101') and m>25000
