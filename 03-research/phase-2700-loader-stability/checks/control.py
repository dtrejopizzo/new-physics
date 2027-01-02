from fractions import Fraction as F
from math import factorial
t,h,b,V,e=map(F,(".912",".012",".1",".0091",".0011"))
assert sum(F(7,2)**i/factorial(i) for i in range(6))>25
assert 96*F(".00001")+F(".000121")<e
assert 2*(F(".0052")*b+e/t**2)**2<F(".003")**2
assert 4*(h*(t*t+F(".08")+e)+F(".0002"))/(50000*(t*t*h)**2)<V
assert b*(1-F(".828")**2)+F(".016")+F(".008")**2/b<F(".049")
J=100000*F(".95")**2*h*h*b*b/(1-b)
assert J==4*F(".19")**2
lower=b*b*(1-J*F("1.19")**2/4)
upper=F(".09235")**2+F("2.25")*(2*F(".103")**2*V+V**2)
print("upper",upper,"lower",lower)
assert upper<F(".0092")<lower==F(".0094887879")
assert b*b*(1-100000*2*h*F(".000121")*b)==F(".0097096")
