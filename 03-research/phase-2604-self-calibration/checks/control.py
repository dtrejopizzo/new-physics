from fractions import Fraction as F
risk=2*(F(1,64)+F(4,10000)+F(1,256))+F(8,10000)
assert risk<F(1,16)
assert 2*F(1,2**16)/(2**16-1)<F(1,10000)
for e in (F(1,10),F(4,5),F(1)):
    q=e**3*(2-e)/4
    for j in range(1,33):
        a,h=F(1,2**j),F(3,4)
        r=e**3*a*a*h/(8*q)
        assert q*q*r**4==e**6*a**8*h**4/(256*(2-e)**2)
        t=F(1,2)
        while 3*t>r: t/=2
        assert r/6<t<=r/3
assert F(1,4)*F(1,2)==F(1,2)*F(1,4)
print('96 scales; risk bound',risk)
