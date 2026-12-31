"""Dimensionless exact checks of the finite frontier certificates."""
from fractions import Fraction as F

a, c = F(9,16), F(1,2)
b = 1-a
C = a*a+b*b+2*a*b*c
switch = a*(a-b)*(1-c)/(2*C)
assert (C,switch) == (F(193,256), F(9,386))
print("C", C, "switch", switch)
for r in (F(1,16), F(1,64)):
    v = 1-r
    price = 2*r*C*b-a*b*(a-b)*(1-c)
    assert (price >= 0) == (r >= switch)
    print("r", r, "single triple risk", v-v*v*C, "beta/v^2", price)

a, b, z = F(3,4), F(1,4), F(3,4)
P0 = a*c*a+(b*a-a*a)*z-a*b*c*z*z
r = -P0/(2*(a*c+b*z-P0))
q, v = 1-2*r, 1-r
U, N = a+b*z*z, a*a+2*a*b*c*z+b*b*z*z
m = q*U+2*r
assert 0 < r < F(1,16)
assert r < a*(a-b)*(1-c)/(2*(a*a+b*b+2*a*b*c))
assert N/m == (b+a*c/z)/q == a*(a+b*c*z)/(q*a+2*r)
y0 = v*v*N/(m*m)
gamma = y0*q*U/2
alpha = v*v*N/m-2*gamma
assert 0 < y0 < 1 and alpha > 0 and gamma > 0
slope = r*r*q*q*a*b
intercept = gamma*alpha*(gamma*q*b-v*v*b*b/2)/(y0*y0)
assert slope > 0 and intercept > 0
def entries(y):
    return ((gamma+r*y)*(alpha+q*y*a)-v*v*y*a*a/2,
            -v*v*y*a*b*c/2, (gamma+r*y)*q*y*b-v*v*y*b*b/2)
h,k,l = entries(y0)
assert h+k*z == k+l*z == 0
for y in map(F, range(5)):  # five values determine a quartic
    h,k,l = entries(y)
    assert h*l-k*k == y*(y-y0)**2*(slope*y+intercept)
print("interior r", r, "z", z, "report squared", y0)
print("risk", v-alpha-2*gamma, "det slope", slope, "intercept", intercept)
