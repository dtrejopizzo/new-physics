from fractions import Fraction as F
from math import prod,factorial
def el(x):
 return sum(F(x)**i/factorial(i) for i in range(100))
assert (F('.06')/2)**2<F('.001')
assert 24*(4*F('.01')/2)**2+F('.03')<F('.04')
assert 24*(4*F('.01')/2)**2+F('.19')<F('.20')
assert 13**2>161
alpha=F(15,2**24-1)
assert alpha==15*F(2**23,2**24-1)/2**23
print('rank success above ppm',int(10**6*prod(1-F(2**j,2**24) for j in range(4))))
for N,n in [(72500,66000),(100000,70000)]:
 bad=56*N/el(25)
 size=F(8,161)+bad
 miss=13/el(n*F(86679,10**9)-5*alpha*(N-n-2500))+8*N/el(20)+bad+F(2,10**8)
 assert size<F('.05') and miss<F('.05')
 print(N,'size and miss ceiling ppm',int(size*10**6)+1,int(miss*10**6)+1,'sensor bits',24*N)
