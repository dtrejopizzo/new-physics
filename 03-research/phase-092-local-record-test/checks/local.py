"""Check all local vertices and one-sided power using exact rationals."""
from fractions import Fraction as F
from itertools import product
from math import factorial
for A,B,C,D in product(range(2), repeat=4):
    assert A*C <= A*(1-D)+(1-B)*C+B*D
e,r,a,b=F(4,5),F(1,2),F(-1,10),F(2,3)
delta=F(16,312495)
def joint(x,y):
    return e**2*(x*y-r)**2/((1+x*x)*(1+y*y)*(1+r*r))
p=joint(a,a)-delta
q=e*(a*a+r*r)/((1+a*a)*(1+r*r))-joint(a,b)+delta
w=joint(b,b)+delta
L=F(1,100)
pi=[F(x,25) for x in (9,6,6,4)]
assert min(pi)>L and sum(pi)==1
score=p-2*q-w
assert score>F(15,1000)
h=L*(p/(1+L/pi[0])-q/(1-L/pi[1])-q/(1-L/pi[2])-w/(1-L/pi[3]))
assert 0<h<1
x=90000*h
assert 25/sum(x**j/factorial(j) for j in range(30))<F(28,1000)
print("local deterministic vertices",16)
print("Bell score lower",score)
print("reciprocal exponent lower",x)
print("joint alternative success above",1-F(28,1000)-F(1,100000))
