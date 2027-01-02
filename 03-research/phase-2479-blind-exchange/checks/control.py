from fractions import Fraction as F
for a in range(1,101):
    w=F(a,100)
    t=w**4
    assert t/w**2<=w and t**3/w<=1
for i in range(1,41):
    k=F(i,100)
    for h in range(1,41):
        for dh in (-k,k):
            # Numerator inflation at the selected direction followed by
            # denominator distortion and numerator correction elsewhere.
            assert (k*h+k)/(h+dh)<=4*k
            assert (4*k*(h+dh)+k)/h<=7*k
print('100 weights and 3200 quotient perturbations passed')
