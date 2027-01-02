from fractions import Fraction as Q
from math import factorial
p=Q(22,7)
t=Q(1,10**5)
a=Q(2,10**10)
b=Q(1,10**20)
h=p+Q(1,1000)
assert 2*Q(541,1000)*(1+h)**2<19
assert 19+2+3*Q(44,10)<40
L=4*h*20/t
D=(8*p*h*20+16*h*h*800)/t**2
e=b*(a+t)*(24/a**2+8*L/a+D)
assert e<Q(7,100000)
v=Q(32,1000)**2+e
assert 100000*v*v<1
lo=(1-100000*v*v)**2
g=Q(107,1000)
assert Q(997,1000)*Q(98,100)**3*Q(707,2000)*(Q(573,1000)**2-L*a-2*e)>g
x=45000*g*g/64
hi=(Q(2,55000)+Q(2,45000))/(3*g/4)**2+4/sum(x**j/factorial(j) for j in range(21))
assert lo>Q(77,100) and hi<Q(15,1000) and lo>51*hi
assert b*4*p*p/(3*a*a)<4
print('curvature < .00007, response > .107, signal risk > .77, joint risk < .015, ratio > 51')
print('carrier 25000000000000000000, excess energy < 4')
