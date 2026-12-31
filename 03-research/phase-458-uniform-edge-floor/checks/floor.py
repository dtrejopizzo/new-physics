from fractions import Fraction as F
p=F(314,100)
P=F(22,7)
# Scalar fixture B=1-t^2 on [-1,1].
# X^2 <= 32/(2pi)^2 < 1, Y^2 <= X sqrt(2) < 4.
assert 32/(2*p)**2<1
assert F(5,2)**2*2<16 and F(5,2)**4*2<81
err=(2+2*(4+2*9)/p)/(4*p*p)
C=F(2,9)/P**4
print('remainder ceiling in millionths',-(-err*10**6//1))
for v in (200,400,800,1600):
    lower=(C-err/v)/v**2
    print(v,int(lower*10**15))
    if v>=400: assert lower>0
