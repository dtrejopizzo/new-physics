from fractions import Fraction as F
q, eta = F(9, 10), F(4, 5)
assert q/9 == F(1, 10)  # pi > 3 gives strict bound
assert F(1, 8)+F(1, 2) == F(5, 8)
assert all(4*k+h != 0 for k in (1,2,3,4) for h in range(-2,3))
m = 3*q*eta*F(31, 32)/4
e = F(1, 10)
mean = m-2*e**2/m
assert m > F(52, 100) and mean > F(48, 100)
failure = 1/(10000*e**2)+1/(90000*F(4,100)**2)
assert failure < F(2,100)
print('pilot mean modulus lower', m)
print('conditional mean lower', mean)
print('failure upper', failure)
