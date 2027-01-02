from fractions import Fraction as F
t,c,h,e,b=F(9,10),F(9,10),F(4,5),F(521,10**6),F(1,10)
s=t*t*(h*c-2*e)
r=288/(100000*s*s)
assert r<F(851,100000)
a=t*t*h*b
cos=1-2*(F(4,20000)+(2*t*t*e)**2)/a**2
score=t*t*F(4,5)*(h*cos-3*e/2)
assert score>0 and score**2>t**4*h**4*3/4
assert F(5,59)<F(1,8)
print("risk upper",r,"stationary score lower",score)
