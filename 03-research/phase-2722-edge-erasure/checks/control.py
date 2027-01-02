from fractions import Fraction as F
e=F(1,100000)
d=F(1,1000)
a=F(1,25)
v=F(2,3)+17*d
assert e+e*e+5*e*(F(3,2)+5*e)<d
assert 12*d+4*d*(1+4*d)<=17*d
upper=(v+a+(v+16*d*d/a)/(1-1/(1000*a)))/(F(1,2)-d)**2
lower=4/(F(1,2)+e)
assert upper<6 and lower>F(799,100)
print(upper,lower,1-upper/lower)
