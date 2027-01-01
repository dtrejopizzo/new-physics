from fractions import Fraction as F
# one-sided boundary density kernel
c=(4,-6)
for j in range(2):
    assert sum(F(a,i+j+1) for i,a in enumerate(c))==int(j==0)
assert sum(F(a*b,i+j+1) for i,a in enumerate(c) for j,b in enumerate(c))==4
# Unit mass triangle on the central half of a cell in rescaled units
assert F(1,2)*F(1,2)*4==1
assert F(16**2,2)==128
# Gram bound is max squared norm under disjoint support
assert 6*128==768
# growth exponents in N for m proportional to N and K=N^(1/5)
a=F(1,5)
for name,power in [('pilot bias squared',-4*a),('pilot variance',a-1),
                   ('phase approximation',-2*a),('phase variance',3*a-1),
                   ('calibration transfer',2*a-4*a)]:
    print(name,power)
    assert power<=-F(2,5)
# Naive sum instead of Gram control gives a weaker bound
assert 3*a-4*a==-F(1,5)
