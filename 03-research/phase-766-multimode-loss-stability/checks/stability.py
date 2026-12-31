from fractions import Fraction as F
p=F(22,7)
A=p/F('.68')
r=F('.00002')
gap=10**7
delta=F('.08')**2/8+2*r*A+F('.734')*(4*A+(2*A+F('.08'))*A)/gap
theta=A*(6/r+300)/gap**2
d=delta**2+theta
assert delta<F('.001') and theta<F('1.4e-8') and d<F('1e-6')
# squared differences of binary dilations and gauge remainder
assert (F('.34')**2+F('.06')**2)/2+F('.14')*F('.06')+F('.14')**2/2<1
M=100000
a=F('.2')
floor=4/(M*(F('.11')+F('.02')+480*F('.00001'))*(1+1/(1-2*a*a))+2*p*p/a**2)
assert F('.0118')**2<floor
assert F('.00088')**2>8*a*a*2*12*M*d*d
lower=(F('.0118')-F('.00088'))**2-8*a*a*12*d
miss=(F('.00252')+delta)**2
m=50000*(1-F('.89')**6)*(1-miss)
risk=2*(1/m+3/m**2+F('1e-10')+(F('.003080')+2*miss)**2)
for x in (delta,theta,d,floor,lower,risk):
    print(x*10**12//1,x*10**12//1+1)
assert lower>F('.000115') and risk<F('.000101') and m>25000
