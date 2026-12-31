from fractions import Fraction as F
R=6
e=F(2**3,6*R**2)+F(1,5*4*R)
u=4*e*e
pi=F(22,7)
peak=F(3,4)*pi*2*8*R/8192
slope=F(3,4)*pi*2*pi*(8*R)**2/8192**2
assert peak<F(28,1000) and slope<F(51,100000)
q=F(199,200)**8
z=F(4,5)
tail=((1-q+q*z)**20/z**19)**2500
assert tail<F(1,10**6)
risk=(F(24,47500)+u*u)/(1-u)**2+F(2,10**6)
print('one body error',e,'contrast floor',1-2*u)
print('risk upper millionths',-(-risk*10**6//1))
assert risk<F(586,10**6)
