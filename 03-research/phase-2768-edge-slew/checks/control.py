from fractions import Fraction as F
eta,K=F(4,5),F(2)
gap=F(3,4)
det=1-1/(1+gap**2)
assert det==F(9,25)
c=det/8
alpha=F(1,20)
for D in (1,10,100,1000):
    h=alpha/D
    assert (1+K*K)*D**2*h**3/(3*eta)<=c*h/4
    assert D*c*h/4==c*alpha/4
print('synthetic Gram determinant',det,'scaled squared distance floor',c*alpha/4)
