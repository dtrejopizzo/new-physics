from fractions import Fraction as F
a=F(1,1000)
T=10**6
R=10**10
assert 4*10**6-9>1900**2
assert 1+F(38,10)+F(38,10)**2/2>3
assert 6*a+F(6,950)<F('.013')
pi=F(22,7)
assert 2*(pi**2)*F(8,3)+pi*pi*F(8,3)<200
assert (640+3*63+3*9)<=1000
tail=F(7500,T)+F(750,T*T)
cut=2*F(10+2*T,R)+2*T*(F(4,R)+F(6,R**2))
err=4*tail+cut+F('.013')
assert err<F('.045')
assert F(1,32)-err/8>F(1,40)
assert 4*10**6*F(750,T*T)**2<1
print('one tail',tail,'cutoff',cut,'total norm error',err)
print('visibility > 1/40; energy < m+9')
