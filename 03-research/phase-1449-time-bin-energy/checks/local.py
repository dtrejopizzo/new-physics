from fractions import Fraction as Q
from math import factorial
pi=Q(22,7)
B=Q(26,5)
L=Q(16,5)
A=Q(80,3)
assert sum(Q(10**i,factorial(i)) for i in range(20))>10000
assert A<B**2 and L**2>10 and B*pi<17
assert A*pi**2/2<12**2 and 2*A*pi**4<73**2
assert B*L<17 and 2*B*12<125 and 2*(17*12+B*73)<1170
assert 2*B*17<178
assert 12+A*L/2<55
assert 73+89*L+A*12/2<520
assert 520+55*12+55*A/2<2000
assert 520+A*55/2<1300
assert 17*125<6*20**2 and 125*1170<6*160**2
c=160
scatter=Q(2*80*2200,(6**3)*c*c)
tail=Q(1300**2,6**4*c**3)
cost=16*(scatter+tail)
base=Q(9999,10000)*c
assert cost/base<Q(7,1000)
assert 17+(A/2+2*pi*c)*B<5400
assert Q(201,100)**2*Q(9999,10000)>4
assert Q(201,100)*B<11 and Q(201,100)*5400+Q(11**3,2)<11600
print('overhead upper',cost)
print('signed injection lower',base)
print('ratio ppm <=', -(-cost*10**6//base))
