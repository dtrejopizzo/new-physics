from fractions import Fraction as F
b=F(7,2)
c=b*b/2
eps=F(117,10**6)
assert (F(894,1000)**2<F('.8') and eps*b*F('.894')>F('.000365'))
gap=(1-F('.8')/F('.83'))*(1-F('5.937')/b**2)
# centered second derivative test
point=25*eps+F(9000,6*1250**2)
loss=2*b*b*F('.41')*eps+2*point
print('ideal lower millionths',int(gap*10**6),'point upper millionths',int(point*10**6)+1,'remaining lower millionths',int((gap-loss)*10**6))
assert gap-loss>F(1,144)
assert F('31.0')*F('1.000001')<32
assert 3515*F('1.000001')<3520
assert F(500)*7040/F('.9999')<3600000
# truncation at t=1.5, exp(-250)<2^-250
assert 32*10**9<2**250
# smoothstep 1-10s^3+15s^4-6s^5, duration 1/4
assert 4*(30+60+30)<=480 and 16*(60+180+120)<=5760
assert F(32,2**250)*(480+5760+500*480)/500<F(1,10**9)
print('inverse norm below 12, cutoff command and slew below one billionth')
actual=32**2+3520+c*(32+c)
assert actual+(20+c)**2+3514<9000
assert 32*((32+c)*32+3520)+64*3520+3600000+c*actual<5000000
assert (70*eps+(32+c)/9800)**2<2*point
assert F('.41')**2*b*b>2
