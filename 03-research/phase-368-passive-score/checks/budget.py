from fractions import Fraction as F
eta, a, b0, b1 = F(19,20), F(1,25), F(9,20), F(451,1000)
margin = eta**2/4 - eta*a/2 - b1**2
upper = (1-16*b0**4)*F(1001,1000)/(4*99000)
lower = 1/(10/a**2 + 100000/(F(1,4)-a**2))
assert margin>0 and upper<F(88,10**8) and lower>F(24,10**7)
assert upper/lower < F(37,100)
print('determinant margin',margin,'risk upper',upper,'risk lower',lower,'ratio bound',upper/lower)
