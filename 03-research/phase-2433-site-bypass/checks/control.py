from fractions import Fraction as F
for j in range(-100,101):
    t=F(j,10)
    x,y=(1-t*t)/(1+t*t),2*t/(1+t*t)
    assert x*x+y*y==1
    assert (-y)*y-x*x-1==-2
    assert F(1,2)+((1-y)**2+x*x+(-1-y)**2+x*x)/8==1
    assert ((-1-y)**2+x*x)/16==(1+y)/8
assert F(1,2)-F(1,400)-F(1,20)>F(44,100)
print("201 phase points: determinant, bypass norm, transfer modulus and margin passed")
