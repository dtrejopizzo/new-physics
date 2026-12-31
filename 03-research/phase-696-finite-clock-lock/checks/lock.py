from fractions import Fraction as F
mu=F(1,8)
m=F(3,10)
strong=F(1,2)*F(5,6)*2*m*F(9,16)-F(1,2)*F(1,16)
assert strong==F(7,64)
# Use 3/4 ab bound with remainder 1
strong=F(3,4)*F(5,6)*2*m*F(9,16)-F(1,16)
assert strong>=mu
C=F(25,16)/mu**2
assert C==100
N=50000
assert 4*C/(N+1)<F(9,100)**2
print("curvature lower", strong, "used",mu,"risk constant",C)
print("emissions",2*N,"joint error upper",4*C/(N+1))
