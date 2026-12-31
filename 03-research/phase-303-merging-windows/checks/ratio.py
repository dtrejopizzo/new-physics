from fractions import Fraction as F
# Conservative bounds using NCL2, not a new eigenvalue computation.
a,b=F(350,2000),F(351,2000)
c=1-b*b/2
dmin=c*(a*a/6-b**4/120)
dmax=b*b/(6*c)
lo=1/(1-dmin)**2
hi=1/(1-dmax)**2
assert F(101,100)<lo<hi<F(1011,1000)
print('Central gap slope between 1.010 and 1.011')
for alpha in (F(1,4),F(1,2),F(1),F(2)):
 q=max(0,1-alpha)
 print('alpha',alpha,'relative coefficient in millionths',
       10**6//(1+hi*q),-(-10**6//(1+lo*q)))
