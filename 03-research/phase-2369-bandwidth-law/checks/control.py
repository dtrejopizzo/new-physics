from fractions import Fraction as F

# log(16/9)>1/2 by exp(1)<3<(16/9)^2
# factorial j >= 2^(j-1) for j>=1, strict for j>=3
assert 3<F(16,9)**2
# k/2 <= exp(k/4) via 1+x+x^2/2 >= 2x
assert (-1)**2-4*F(1,2)*1<0  # negative discriminant
# prefactor after division by k, k>=8, pi>3
assert (4+F(2,64))/48<F(1,8)
assert F(22,7)/16+F(1,4)<F(1,2)
print("Taylor absorption margins verified")
