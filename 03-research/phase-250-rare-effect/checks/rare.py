from fractions import Fraction as F

# Characteristic polynomial for scaled symmetric slack, eigenvalue lambda = sqrt(3)*x.
def poly(v,x):
    return 3*(4-x)*(1-v-x)-16*v*v
assert poly(0,1)==0
assert poly(F('.5687293044'),0)>0>poly(F('.5687293045'),0)
for i in range(101):
    v=F(i,100)
    assert poly(v,1-v)<=0
    assert poly(v,-2)>0
    # discriminant of the unscaled 2-by-2 eigenvalue radical
    assert 3*(5-v)**2-4*poly(v,0)==3*(3+v)**2+64*v*v
# Intact JEP1 negative slack expressed in units sqrt(3)/16.
# JEP1 matrix in these units: diagonal 3,1 and off diagonal 5/sqrt(3).
for x in (-2,-1,0,1,2):
    assert poly(1,x)==3*(3-x)*(1-x)-25
print('101 slack checks; classical, onset and intact polynomials agree')
