from fractions import Fraction as F
# Coefficients of S^2 and S alpha in the prefix remainder.
assert 4*12<=120
assert 4*4+4*4+4+2<=120
assert 2+8*(120+120**2)<200000
assert 8*5<200000
# At d=4/5 the hidden coefficient exceeds 1/4.
assert 3**2>8
d=F(4,5)
b=F(1,4)
r=(1-d)/3
A=(1/b+4*(1+r))/r
assert A==124
N=2
m=F(1,5)
s=F(9,50)
for depth in (0,1,4,8,16):
    p=s/(2*2**depth)
    R=200000*N*N/p**2
    floor=m*(p/(2*A))**4/R**(2*depth)
    power=len(str(floor.denominator))-len(str(floor.numerator))
    if floor*10**power<1:
        power+=1
    assert F(1,10**power)<=floor<F(10,10**power)
    print(depth,p,power)
