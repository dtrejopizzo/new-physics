from fractions import Fraction as F
c,s=F(24,25),F(7,25)
h,e=F(1,500),F(1,50)
a=(1-e)/2
g,d=F(1,1000),F(1,2500)
assert c*c+s*s==1 and s/c<=F(1,3)
assert e/6>3*h/2
assert h*(c-s)>g
# negative eigenvalue magnitude l in [a-h*s, a+h*(c+s)]
lo,hi=a-h*s,a+h*(c+s)
r1=a*s/(a*c+lo)
r3=h*s/(h*c+lo)
assert r1*r1+r3*r3<F(1,9)
assert F(9,10)*min(a*s/(a*c+hi),h*s/(h*c+hi))>d
assert 2*lo>c and 2*hi<F(99,100)
# if t < .99, q of PCF1 exceeds .05
assert c*c+s*s*F(9,10)**2>F(99,100)**2
assert (1-e)**3>F(95,100)**2
print("bias interval",2*lo,2*hi)
print("success loss at least",g*d*d/1600)
print("recovery root above 19/20")
