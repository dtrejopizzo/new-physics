from fractions import Fraction as Q
from math import factorial
eta=Q(996,1000)
assert 1-Q(5,40**2)>eta
u=eta**2/8
p=(u,eta/4-u,eta/2-u,1-3*eta/4+u)
info=sum(u*u/x for x in p)
assert Q(328,1000)<info<Q(1,3)
assert Q(1,8)*(2+Q(2,3))==Q(1,3)
s=eta**2*Q(98,100)**2*Q(707,1000)/2
def lower(x):
    return sum(x**j/factorial(j) for j in range(21))
t,h=Q(16,1000),Q(22,1000)
failure=4/lower(55000*t*t/2)+2/lower(45000*h*h/4)
assert failure<Q(1,20)
radius=(Q(1415,1000)*t+h)/(s-h)
assert radius<Q(143,1000)
print('ideal aperture information',info,'gain lower',s,'radius upper',radius)
