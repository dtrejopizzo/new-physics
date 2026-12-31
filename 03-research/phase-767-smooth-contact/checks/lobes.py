from fractions import Fraction as F
p=F(22,7)
A=p/F('.68')
G=10000
s=F('.734')
B=s*s/G
assert 2*A<F('9.25') and 8*p*A<117 and (8*p)**2*A<3000
assert 16*A<74 and 16*A*8*p<1870
assert 16*A*(8*p)**2+4*3000<60000
assert F('.08')+B*100<F('.09')
assert 74*(1+20*B)<75 and 1870+2*B*(117*74+10*1870)<1900
assert 117*(1+20*B)<118
assert (F('.08')+75)**2+1900<7600
assert 118+10*76<880
f2=1870+2*74*10+A*880
assert f2<7500
assert 117+10*10<217+1
f3=60000+3*1870*10+3*74*880+10*(1900+2*75*76)+(F('1.5')*A*A+F('.09')*A)*7600
theta=s*f3/G**3
det=F('.04')**2*F(5,16)+F('.04')**3/6
tail=F(8,1001**2-1)*B*F('1.5')*A*A
delta=det+tail+s*s*A*(217+f2)/G**2+theta
d=delta**2+theta
assert d<F('1e-6') and delta<F('.000702')
print('F2 F3 tail',f2,f3,tail)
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
