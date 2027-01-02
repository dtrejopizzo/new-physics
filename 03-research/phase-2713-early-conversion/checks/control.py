from fractions import Fraction as F
g=F(5,7)
t,h,d,b,E,V=map(F,(".912",".012",".001",".1",".004",".0086"))
assert 4*d*F("2.24")<F(".009")
assert 4*d*(2*t+F(".24"))+F(".0011")<F(".021")
assert 2*(F(".0142")*b+F(".0011")/t**2)**2<E**2
H=g*(t*t+F(".08"))+4*(2*t+F(".24"))/42+F(".021")
assert 4*(h*H+F(".0002"))/(50000*(t*t*h)**2)<V
risk=b*b-F(".4")*(F(".995")*(F(".92")*g*b)**2-2*g*b*E-E**2)+F(".04")*((g*b+E)**2+V)**2/b**2
assert risk<F(".00934")<F(".0094887879")
print("early risk upper",risk,"one-body multiplier",g)
