from fractions import Fraction as F
from math import factorial,comb
mom=lambda n:F(factorial(10+n),factorial(10)*2**n)
mu=mom(1)
fourth=sum(comb(4,j)*(-mu)**(4-j)*mom(j) for j in range(5))
assert fourth==F(429,16)<F(26,5)**2
tail=F(2,11*8**11)/F(63*3,256)
assert tail<F(6,10**6)**2
eps=F(10,2*10**5)*F(26,5)+F(22,7)*F(6,10**6)
assert eps<F(28,100000)
N,k,d=100000,250,2**16
q=F(4,1000)
x=(N*q-k)**2/(2*N*q)
ex=sum(x**j/factorial(j) for j in range(70))
assert d**2/ex<F(3,50)**2
assert (F(3,50)+F(3,100))**2<F(1,100)
assert F(50,d)<F(3,100)**2
risk=2*q+6*F(28,100000)
assert risk<F(1,100)
print('fourth',fourth,'gate norm bound',eps)
print('tail exponent',x,'false acceptance upper',F(81,10000))
print('uniform trace norm upper',risk)
