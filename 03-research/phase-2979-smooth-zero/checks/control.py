from fractions import Fraction as Q
from math import factorial
pi=Q(22,7)
w=Q(3,5)
tail=pi*pi*w**3/36
err=2*w/100
assert (2*(w-tail)-1)*(1-2*tail)>err
assert 1-2*Q(2,5)>err
L=1-2*tail-err
assert L>Q(86,100)
s=Q(997,1000)*L**2*Q(98,100)**3*Q(707,1000)/2
def lower(x):
    return sum(x**j/factorial(j) for j in range(21))
t,h=Q(16,1000),Q(22,1000)
assert 4/lower(55000*t*t/2)+2/lower(45000*h*h/4)<Q(1,20)
rad=(Q(1415,1000)*t+h)/(s-h)
assert rad<Q(21,100)
assert 100000*Q(1,1000)**2/2==Q(1,20)
print('tail <=',tail,'tag contrast >=',L,'radius <=',rad)
