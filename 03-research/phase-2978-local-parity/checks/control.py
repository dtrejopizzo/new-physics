from fractions import Fraction as Q
from math import factorial
w=Q(3,5)
assert w*(1-(Q(22,7)*w)**2/36)>Q(1,2)
eta=Q(997,1000)
s=eta*Q(98,100)**3*Q(4,5)**2*Q(707,1000)/2
def lower(x):
    return sum(x**j/factorial(j) for j in range(21))
t,h=Q(16,1000),Q(22,1000)
failure=4/lower(55000*t*t/2)+2/lower(45000*h*h/4)
radius=(Q(1415,1000)*t+h)/(s-h)
assert failure<Q(1,20) and radius<Q(24,100)
print('two seas: slope >=',s,'radius <=',radius)
print('ideal trace lower',Q(4,5)**4*eta/(4-eta))
