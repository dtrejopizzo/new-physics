from fractions import Fraction as F
t,h,b,V=map(F,(".912",".012",".1",".009"))
assert 4300*95>=400000 and 50+F(125,2)<113
assert 2*(F(".0052")*b+F(".000121")/t**2)**2<F(".001")**2
assert 4*(h*(t*t+F(".080121"))+F(".0002"))/(50000*(t*t*h)**2)<V
assert b*(1-F(".92")**2)+F(".012")+F(".006")**2/b<F(".028")
risk=F(".0856")**2+4*(2*F(".101")**2*V+V**2)
print("risk upper",risk)
assert risk<F(".0085")<F(".008556")
