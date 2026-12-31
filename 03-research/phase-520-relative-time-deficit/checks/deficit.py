from fractions import Fraction as F
d=16
pi=F(22,7)
g=F(16,15)
def sinc(x):
    u=(x*pi)**2
    return max(0,1-u/6+u**2/120-u**3/5040)
assert F(1,60)**2<4*F(1,6)*F(3,5040)
pairs=sum((d-l)*sinc(F(l,d)) for l in range(3,d))
# integral sqrt(8/30) t^(5/2) dt over [0,1/2]
integral=F(1,28)*F(365,1000)
assert F(365,1000)**2<F(4,30)
gap=4*pairs*integral/(d**3*g*F(8,5)*8*pi**2)
print('gap lower billionths',int(gap*10**9))
assert gap>F(5898,10**9)
B=10000
assert (64+5/(9*g))/B<F(81,1000)**2
assert F(540332,10**6)-F(1,d)-F(81,1000)>F(3968,10000)
