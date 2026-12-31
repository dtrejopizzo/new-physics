from fractions import Fraction as F
a=F(8,100)
s=a+a*a
f=a+7*a*a+6*a**3+a**4
v=(f+s*s)/4+F(98,256)*s*s
assert v<F(4,100)
assert 4*v/25000<F(26,10000)**2
d=F(99,100)**2
lower=4/(F(50000,12)/(1-F(18,400))+F(2000,9))
assert lower>F(87,100000)
for g,b in [(F(95,100),F(72,100000)),(F(1),F(66,100000))]:
    assert F(24,50000)/g**2 < (F(231,10000) if g<1 else F(220,10000))**2
    upper=((F(231 if g<1 else 220,10000)+F(26,10000))/d**2)**2
    print('coherence',g,'upper',upper,'classical lower',lower)
    assert upper<b
