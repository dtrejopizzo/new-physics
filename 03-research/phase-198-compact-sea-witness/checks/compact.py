from fractions import Fraction as F
D=128
s=F(1,100000)
b=F(1,9*D)
pi=F(22,7)
L=pi/40+pi*768
x=s/2
score=(1-b)**2*(x-x**3/6)-b*b-L*s*s
print('aperture in W',1+4*D,'score lower trillionths',score*10**12//1)
assert score>F(39,10**7)
