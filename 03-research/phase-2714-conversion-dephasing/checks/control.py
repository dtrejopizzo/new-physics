from fractions import Fraction as F
from math import factorial
t,b,h,p,E,V,u=map(F,(".912",".1",".012",".04",".004",".00931",".602"))
g=F(5,7)
assert g*(F(".92")*(1-p)-p)>u
assert 2*(F(".0148")*b+F(".0011")/t**2)**2<E**2
H=g*(t*t+F(".08"))+8*(t+F(".12"))/42+F(".021")
assert 4*(h*(H+2*p)+F(".0002"))/(50000*(t*t*h)**2)<V
assert -F(".8")*F(".995")*b*b*u+F(".8")*b*E+16*b*(g*b+E)*((g*b+E)**2+V)<0
risk=b*b-F(".4")*(F(".995")*u*u*b*b-2*u*b*E-E**2)+4*((u*b+E)**2+V)**2
assert risk<F(".009479")<F(".0094887879")
d=64*F(22,7)**2/4300**2
assert 3*d/(1-d)<F(".000104")
assert sum(F(12**k,factorial(k)) for k in range(24))*F(".000007")>1
lower=b*b*(1-100000*2*h*b*F(".000111"))
assert lower>F(".009716")
print("small exposure upper",risk,"adverse profile lower",lower)
