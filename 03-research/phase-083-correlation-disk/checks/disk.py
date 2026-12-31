"""Exact constants of the joint calibration comparison, with pi squared < 10."""
from fractions import Fraction as Q
from itertools import combinations

# H(0) and H(pi/2) map occupied pairs to their complements.
# c(i e1)=i(a1* - a1) gives the indicated extra phase during the final flip.
for pair in combinations(range(4),2):
    sign = (-1)**sum(pair)
    phase = -1 if 0 in pair else 1
    other = tuple(j for j in range(4) if j not in pair)
    assert sign == (-1)**sum(other)
    assert phase == -(-1 if 0 in other else 1)
    # Matrix entries of H(pi/2) are i times phase times sign.
    assert sign**2 == 1 and -(phase*sign)*(-phase*sign) == 1
    assert phase*sign**2 + (-phase)*sign**2 == 0

v = Q(99,100)
visibility = (1-Q(4,900))**2
assert visibility > v
a = Q(1,8)
radius = Q(9,50)
assert 2*a*a < radius*radius
upper = 2*(Q(1,40000)+(1+a*a)*(1-v*v)/5000)/(v*v)
lower = 4/(100000/((1-radius)*(2+radius))+128*10)
assert 2*(40000+2*5000)==100000
assert upper < Q(60,10**6) < Q(69,10**6) < lower
print("minimum model visibility", visibility)
print("paired joint MSE at most", upper)
print("passive joint minimax MSE above", lower)
