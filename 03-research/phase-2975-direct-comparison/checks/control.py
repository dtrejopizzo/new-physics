from fractions import Fraction as Q
from math import factorial
def lower(x):
    return sum(x**j/factorial(j) for j in range(21))
d=Q(97,100)
k=Q(995,1000)**3*Q(98,100)
z=Q(16,100)*Q(22,7)
ratio=1-(1-k)*(1-z*z)
assert ratio<Q(975,1000)
s=d*k*Q(707,1000)
t,h,b=Q(16,1000),Q(22,1000),Q(2,1000)
e=h+Q(1415,1000)*b
assert 4/lower(55000*t*t/2)+2/lower(45000*h*h/4)+Q(1,10**8)<Q(1,20)
radius=(Q(1415,1000)*(t+b)+e)/(s-e)
assert radius<Q(8,100)
print('center Fisher ratio <=',ratio,'direct gain >',s,'direct radius <=',radius)
gap=d*k*k*(1-ratio)-Q(20,1000)
assert gap>Q(3,1000)
print('perturbed trace gap >=',gap)
