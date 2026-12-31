"""Rational upper bounds for the integral and informative branch."""
from fractions import Fraction as F
T = 1
W = 32
L = 400
N = 100000
slope = 4
knots = 16
c2 = slope + 1
w1 = 1 + F(1,2)
w2 = c2 + 2 + F(1,4)
w3 = c2 + 4 + F(5,2)*c2 + F(9,4) + F(1,8)
sup = 4
assert sup**2 * 3 >= W
variation = 2*slope*knots
bound = variation*sup + w3 + 3*w2*W + 3*w1*W**2 + W**3
s = bound**2/L**6
print("w derivatives", w1,w2,w3)
print("overlap numerator",bound)
print("informative weight upper",s)
print("risk lower",1-N*s)
print("necessary shots at risk 1/2", -(-s.denominator//(2*s.numerator)))
assert 1-N*s > F(96,100)
assert 1-1250000*s > F(1,2)
# log(2) = 2 atanh(1/3), lower partial sum
log2_lower = 2*sum(F(1, (2*j+1)*3**(2*j+1)) for j in range(8))
threshold = (1-s)*log2_lower/s
print("stronger necessary shots at risk 1/2", -(-threshold.numerator//threshold.denominator))
assert threshold > 1900000
