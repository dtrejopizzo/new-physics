from fractions import Fraction as F
from itertools import product
n=5555
N=9*n
# Fourier slots with d as time unit. A harmonic of order at most four
# cannot join distinct pairs on the contemplated period grids.
for period in (630,720,1800):
    step=2*period//9
    assert 9*step==2*period
    assert step-1>4
    for u,v in product((0,1),repeat=2):
        for k in range(-4,5):
            for lag in (-1,0,1):
                if k+v-u+step*lag==0:
                    assert lag==0 and u-v==k
for j in range(n+1):
    assert abs(2*j-n)>=1
# Cauchy lower bound for average inverse squared imbalance.
avg=F(0)
# recurrence avoids repeated binomial evaluations
c=1
for j in range(n+1):
    avg+=F(4*c,1+(2*j-n)**2)
    c=c*(n-j)//(j+1)
avg/=2**n
assert avg>=F(4,1+n)
lo=F(N*(N-1),9)*avg
print('integer lower bounds on mean squared complex error')
print('all tags',N*(N-1)*2//(9*n*n))
print('fair tags',lo.numerator//lo.denominator)
