from fractions import Fraction as Q
from math import factorial
pi=Q(22,7)
w=Q(3,5)
a=pi*pi*w**3/36
tail=1-2*a
assert tail>Q(88,100)
assert (2*(w-a)-1)*tail>Q(7,100)
eps=Q(1,50)
assert Q(49,100)*tail>2*w/10
assert 1-Q(1,10)*eps**2>Q(98,100)
assert tail-w*eps-2*w*eps/10>Q(86,100)
assert pi*pi/3<4
assert w*(Q(1,100)+Q(1,5)*w+4*w*w/3)<Q(1,2)
s=Q(997,1000)*Q(98,100)**3*Q(86,100)**2*Q(707,1000)/2
def lower(x):
    return sum(x**j/factorial(j) for j in range(21))
t,h=Q(16,1000),Q(24,1000)
assert 4/lower(55000*t*t/2)+4/lower(45000*h*h/4)<Q(1,20)
radius=Q(1415,1000)*(t+h)/(s-Q(1415,1000)*h)
assert radius<Q(27,100)
print('tail product >=',tail,'gain >=',s,'radius <=',radius)
