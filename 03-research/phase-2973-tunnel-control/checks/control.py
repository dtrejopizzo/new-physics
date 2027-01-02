from fractions import Fraction as Q
from math import factorial
pi=Q(22,7)
a=Q(1,20)
tail=20*(a*a/200+2*a/200**2+Q(2,200**3))
b=Q(1,8)
v=4*(a*a+tail)+4*Q(1,100)*(Q(1,12)-1/(2*pi*pi))
assert v<Q(81,100)*b*b
ex=sum(Q(40)**j/factorial(j) for j in range(90))
e=Q(1,10**10)
assert 2*5*(150+200*8)/ex<e
gap=898
assert 2*50*3**2-2*e-2*e-Q(10,9)>gap
T=pi/(2*(Q(1,2)-2*b))+1
assert T<8
err=2*(2*b/gap*(1+Q(10,9)/gap)+8*(2*e+(b+2*e)*b/gap))
assert err<Q(85,100000)
print('variance bound',v,'duration upper',T,'vector bound',err)
