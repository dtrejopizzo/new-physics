from fractions import Fraction as F
from math import factorial
def tail(t):
    return 1/sum(t**j/factorial(j) for j in range(60))
n=5500
k=F(7,4)
assert k*k>3 and 18*n==99000
rate=F(n,2)/(1+k*k)
s=F(33,1000)
cut=F(125,1000)
bias=F(2,1000)
bad=tail(rate*(cut-bias-s)**2)
false=(F(15,100)+bad)**3
miss=36*tail(rate*(F(245,1000)-bias-cut)**2)
lower=F(15,100)*6*s*s/(8*F(22,7)**2)
assert false<F(4,1000) and miss<F(4,1000)
assert lower>F(12,10**6)
print('false bound ppm',int(false*10**6)+1)
print('ideal-source miss bound ppm',int(miss*10**6)+1)
print('mean deficit lower millionths',int(lower*10**6))
