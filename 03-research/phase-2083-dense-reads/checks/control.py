from fractions import Fraction as F
# Check positive semidefinite slack in squared branch norm.
n=0
for k in range(1,20):
    p=F(k,20)
    for j in range(33):
        z=F(j,8) # squared distance on the unit circle
        for b in [F(0),F(1,16),F(1,2),F(1),F(3)]:
            h=p*b*b/(1-p)
            gap=p*(1-p)*z
            x=p*p*z*b*b
            assert x==gap*h
            assert h+gap>=0 and h-x>=0
            assert (h+gap)*(h-x)-(1-gap)*x==h*h*(1-gap)
            n+=1
print('branch PSD checks',n)
# Squared commutator integral without the 1/(2pi)^2 factor.
# 0..1 integrand <=6, 1..infty <=13 x^2 exp(-x).
assert 2*4*(6+13*2)<300
# K=w=1, eta=1/2, effective efficiency 3/4.
# Cost <= (150 + 18)*theta^2*kappa*D.
theta=F(1,672)
assert 168*theta**2==theta/4
print('safe slope factor',theta)
