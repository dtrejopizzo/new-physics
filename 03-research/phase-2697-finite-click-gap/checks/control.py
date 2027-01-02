from fractions import Fraction as F
t,h,b,d,e=map(F,(".95",".012",".1",".0001",".002121"))
q=t*t*h
assert 2*(e+2*d)**2<(F(".004")*t*t)**2
V=F(".0076")
assert 4*(h*(t*t+e)+2*d)/(50000*q*q)<V
assert (2*F(".054")+F(".054")**2)*b<F(".012")
upper=(F(".07")+F(".3")*F(".012"))**2+F(".09")*(2*F(".101")**2*V+V**2)/b**2
lower=b*b*(1-100000*t*t*h*h*b*b/(1-b))
print("I upper",upper,"Q lower",lower)
assert upper<F(".0074")<F(".00855")<lower
