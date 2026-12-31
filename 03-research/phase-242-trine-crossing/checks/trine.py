from fractions import Fraction as F
b = F('.493')
k = 2*b*b
p = F(1,4)+k*k
r = F(3,4)
assert F('1.4142')**2 < 2 < F('1.4143')**2
assert F('1.7321')**2 > 3
low = p+F('1.4142')*r*k
high = F(1,2)+F('1.4143')*r*F('2.7321')/6
assert low > F('1.001') and high < F('.984')
print('b in [0.493,0.500], visibility 3/4: full > 1.001, restricted < 0.984')
# Squared Fourier magnitudes, with the order of the two signs irrelevant.
for a,c in [(1,0),(3,4),(5,12),(7,24)]:
    u = F(a*a,a*a+c*c)
    v = 1-u
    # frame (sqrt(v),-sqrt(u),0), (0,0,1)
    powers = [v,u,-1]
    mag2 = sum(x*x for x in powers)-sum(powers[i]*powers[i-1] for i in range(3))
    assert 2*mag2 == 3*(1+u*u+v*v) <= 6
print('four exact Fourier controls passed')
