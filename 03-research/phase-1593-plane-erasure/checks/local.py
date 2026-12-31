from fractions import Fraction as F
d=F(1,16000)
assert F(1,3456)>4*d and F(1,4)>8*d
assert 2*F(96,100)-F(283,100)/4>1
assert F(96,100)**2<F(15,16) and F(283,100)**2>8
for i in range(101):
 t=F(i,100)
 c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
 assert c*c+s*s==1 and c*s+(-s)*c==0
for x in range(-10,11):
 for y in range(-10,11):
    r=x*x+y*y
    assert -r+x*x+(-y)*(-y)==0 and x*(-y)+(-y)*(-x)==0
print('blocks',101,'kernel tests',441,'margins',F(1,3456)-4*d,F(1,4)-8*d)
