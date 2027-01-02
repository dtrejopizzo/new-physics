from fractions import Fraction as F
b,t,e=map(F,(".1",".95",".012"))
for h in (e/2,F(1,2),F(1,7)):
    a=((1-h)**2,h*(1-h),h*(1-h),h*h)
    assert sum(h**4/x for x in a)==h*h/(1-h)**2
D=100000*t*t*b*b*e**2/(2-e)**2
J=D/(1-b)
r,x=F(".044"),F(".192")
assert F(25,18)*J**2<r*r and J<x*x
lower=b*b*(1-D*((1+r)**2+(x+3*r)/9)/4)
upper=F(38682766156201,3906250000000000)
print("oracle lower",lower,"matched upper",upper)
assert upper<F(".009903")<F(".009907")<lower
