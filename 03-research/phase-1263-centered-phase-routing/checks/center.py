from fractions import Fraction as F
from itertools import product
cases = 0
for b in range(2,9):
    for cut in range(1,b):
        a = F(cut,b)
        row = [int(i<cut)-a for i in range(b)]
        assert sum(row)==0
        for e in product((-1,0,1), repeat=b):
            dl = dj = -sum(e)
            assert dj+sum(e)==0
            diff = dl+sum(e[:cut])-(1-a)*dj
            assert diff==sum(x*y for x,y in zip(row,e))
            cases += 1
print(cases, "centered shift and Fourier constraints")
