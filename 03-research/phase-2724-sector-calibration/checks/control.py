from fractions import Fraction as F
N,n=100000,1000
a=F(3,20)
e=F(1,10**7)
r=F(1,15000)
alpha=F(1,10)
assert (14*F(7,10)+25*e)/(F(2,5)-4*e)<26
assert F(2,5)-126*e>F(399,1000)
assert 252*e/F(399,1000)<r
assert 2*N*F(19,1000)**2>72
V=(1+r*r/alpha+3*(a+r)**2/(4*alpha**2*n))/(1-1/(alpha*n))
upper=N*(1+alpha+V)/38000+N*r*r+N*2*a*a/2**72
lower=4/(F(2,5)/(1-2*a*a)+20/(N*a*a))
print(upper,lower)
assert upper<F(556,100) and lower>F(935,100)
thermal=4/(F(41,100)*81/79/(1-2*a*a)+20/(N*a*a))
assert thermal>F(888,100)
print(thermal)
