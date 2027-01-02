from fractions import Fraction as F
from itertools import product
from math import factorial
bits=list(product(range(2),repeat=2))
def swap(a,i):return a[::-1] if i else a
def diff(a):return a[0]-a[1]
plus=(1,0)
def coeff(a,b,x,y):
 return F(sum((-1)**(i+j) for i,j in product(range(2),repeat=2) if (swap(a,i),swap(b,j))==(x,y)),4)
for a,b,x,y in product(bits,repeat=4):
 assert coeff(a,b,x,y)==diff(a)*diff(b)*coeff(plus,plus,x,y)
print('joint kernel basis identities',len(bits)**4)
for a,b in product(bits,repeat=2):
 for i,j in product(range(2),repeat=2):
  assert diff(swap(a,i))*diff(swap(b,j))*(-1)**(i+j)==diff(a)*diff(b)
assert sum((-1)**(2*i) for i in range(2))==2
print('constant joint output under common exchange',1)
n=50000
e=F(3,100)
def exp_lower(x):return sum(x**j/factorial(j) for j in range(20))
assert 4/exp_lower(n*e*e/8)<F(1,50)
assert 1/exp_lower(n*e*e/2)<F(1,10**9)
print('attempts',2*n,'joint error below 1/50, one-sided null below 1e-9')
lo=(F('.56')-e)/(F('.80')+e)
hi=(F('.56')+e)/(F('.80')-e)
print('illustrative identified interval',lo,hi)
assert lo>F('.52') and hi<1
