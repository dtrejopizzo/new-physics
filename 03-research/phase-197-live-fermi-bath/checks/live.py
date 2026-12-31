from fractions import Fraction as F
pi=F(22,7)
b=pi/40
h=2*pi*768
L=b+2*h*F(1,4)
s=F(1,100000)
lower=s/2-(L+F(3,8))*s*s
assert b<F(1,10) and lower>F(47,10**7)
print('residual derivative cap',b,'interaction-picture cap',L)
print('connected lower in trillionths',lower*10**12//1)
