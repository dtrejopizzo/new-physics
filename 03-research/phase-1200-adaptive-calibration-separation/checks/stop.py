from fractions import Fraction as F
from math import factorial
g=F(22,225)
A2=4
c,d=F(3,5),F(4,5)
k=g*A2/d**2
assert k==F(11,18) and k<=F(5,8)
# sqrt(k/2)>0.55, threshold 8
T=8
assert F(55,100)**2<k/2<1
assert 2*F(55,100)*T-2*k>F(15,2)
save=g/(2*(1-g))
exp_lower=sum(F(15,2)**i/factorial(i) for i in range(16))
loss=8*A2/exp_lower
assert save-loss>F(3,100)
# On [8,9], distance to the mean is <10. exp(1)<3.
prob=F(1,3**51)
print('fixed g',g,'k',k,'threshold',T)
print('conditional scaled margin above',F(3,100))
print('normalized strict improvement above',prob*F(3,100)/(4*c*c))
