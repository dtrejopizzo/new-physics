from fractions import Fraction as F
for j in range(-100,101):
    t=F(j,20)
    x,y=(1-t*t)/(1+t*t),2*t/(1+t*t)
    u=(1-x)/2
    assert ((1-x)**2+y*y)/4==u
    assert ((1-x)**2+y*y)**2/16==u*u
for i in range(101):
    a=F(i,560)
    assert (F(1,12)-a/3>=F(1,14))==(i<=20)
    assert (F(1,12)-a/3<=F(1,16))==(i>=35)
print("201 phase tests and 101 coupling exponents passed")
