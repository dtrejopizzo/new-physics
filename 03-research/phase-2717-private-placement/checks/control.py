from fractions import Fraction as F
p,g=F(5,64),F(63,65)
t,h,b,E,V,k,y,m=map(F,(".912",".012",".1",".004",".0106",".15",".646",".0045"))
assert g*((1-p)*F(".8624")-p-F(".05"))>=y
assert 2*(F(".0132")*b+F(".0011")/t**2)**2<E**2
H=g*((1-p)*(t*t+F(".181"))+2*p)+8*t/(64*65)+F(".021")
assert 4*(h*H+F(".0002"))/(50000*(h*t*t)**2)<V
v=F(1,50000)
assert v<m*m
fp=4*b*(b+E)*((b+E)**2+V)
assert -4*k*b*b*y+4*k*b*E+k*k*fp/b**2<0
risk=b*b-2*k*((y*y-v)*b*b-2*b*E*(y+m)-E**2)+k*k*(((b*y+E)**2+V)**2+m*fp)/b**2
print("collision",p,"risk upper",risk)
assert risk<F(".00945")<F(".0095979")
