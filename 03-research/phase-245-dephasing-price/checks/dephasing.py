from fractions import Fraction as F
# linear witness (2+v)/(3 sqrt(2)) exceeds 3 sqrt(3)/8
def wins(v):
    return (2+v)**2 > F(243,32)
assert not wins(F('.7556')) and wins(F('.7557'))
assert F(2,9) < F(27,64) < F(1,2)
print('linear witness crossing in (0.7556,0.7557)')
for i in range(101):
    for j in range(101-i):
        p = [F(x,100) for x in (i,j,100-i-j)]
        assert sum(2*t*(1-t) for t in p) <= F(4,3)
print('5151 diagonal weight controls passed')
