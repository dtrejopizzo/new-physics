from fractions import Fraction as F
# Derivative control for k between 1/2 and 5/8.
for k in (F(1,2),F(5,8)):
    assert (2*k+1)**2/(12*k)<F(7,10)
assert F(1,2)*(1-F(1,5))**2>F(1,5)
assert 1-F(5,8)*F(4,5)>F(7,10)*F(5,8)
A2=F(4)
g=F(22,225)
c,d=F(3,5),F(4,5)
k=A2*g/d**2
assert k==F(11,18) and k<=F(5,8)
v2=1+k
v4=3+6*k+k*k
v6=15+45*k+15*k*k+k**3
norm=v6-v4*v4/v2
assert norm>0
reduction=k*(k+3-v4/v2)**2/norm
assert reduction>0
linear=((2+d)**2/(1-g)+A2/v2)/(4*c*c)
assert linear==F(225,29)
upper=linear-A2*reduction/(4*c*c)
print('endpoint SNR',k,'linear',linear,'nonlinear upper',upper)
print('upper ceil ppm',int(upper*10**6)+1)
