from fractions import Fraction as F
from math import factorial
def upper(x):
    return sum(x**j/factorial(j) for j in range(100))+x**100/factorial(100)/(1-x/101)
for t,p in [(F(55,10),F(8,10**9)),(F(69,10),F(2,10**12))]:
    assert t/(1+t*t)/F(251,100)/upper(t*t/2)>p
b=F(1,10**9)
D=117*b/(215*10**9-136*b)
limit=F(44,10**21)
assert D/F(124,10)<limit
sigma=F(1,10**15)
assert (sigma/limit)**2>516*10**6
tol=F(24,10**21)
assert 116/sum(F(32)**j/factorial(j) for j in range(90))<F(2,10**12)
assert F(101,100)*868*10**9*tol/(1-tol)<24*b
assert F(101,100)*38+24<64<F(99,100)*90-24
n=112*10**9
assert sigma**2/n<=(tol/8)**2
print('necessary private copies above',516*10**6)
print('sufficient private copies',n)
print('scalar records per spectral shot',58*n)
