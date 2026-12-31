from fractions import Fraction as F
from math import factorial
N=49
n=2040
eta=F(999,1000)
v=(eta*(1-F(1,500**2)))**N
assert v>F(19,20)
assert n*N<=100000 and 2*N+1==99
# E |z_hat-z|^2 for the uncorrected complex visibility estimator
assert F(4,n)+(1-v)**2<F(1,200)
# bounded increments, union of both real and imaginary two-sided tails
x=n*F(1,4)**2/16
assert sum(x**k/factorial(k) for k in range(30))>1000
assert F(1,2**48)+F(1,4)<F(1,2)<v-F(1,4)
assert sum(F(7)**k/factorial(k) for k in range(20))>1000
print("electrons",n*N,"phase settings",2*N+1)
print("gain floor ppm",int(10**6*v),"null upper",F(1,2**48))
print("complex MSE ceiling ppm",-(-10**6*(F(4,n)+(1-v)**2)//1))
