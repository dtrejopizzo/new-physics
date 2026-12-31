from fractions import Fraction as F
from math import factorial
p=F(19,20)*(1-F(1,256)**2)
assert p*p/2>F(9,20)
n=50000
m=20000
e=F(7,100)
x=F(1,10)
assert 2*e**2<(x-x**3/6)**2
def tail(z):
    return 1/sum(z**i/factorial(i) for i in range(40))
assert 2*tail(F(n,200))+8*tail(m*e*e/8)<F(1,10000)
for a,b in [(F(1,2),F(1,2)),(F(1,3),F(3,4))]:
    w={(i,j):(a if i else 1-a)*(b if j else 1-b) for i in range(2) for j in range(2)}
    for fn in (lambda i,j:1,lambda i,j:i,lambda i,j:j):
        assert sum(v*(i-a)*(j-b)*fn(i,j) for (i,j),v in w.items())==0
    print(a,b,'efficient',4*sum(v*(i-a)**2*(j-b)**2 for (i,j),v in w.items()))
print('50000 attempts, tail < 1/10000, ideal angle < 1/5')
assert p*p/2>F(901,2000)
y=F(11,100)
assert F(10,7)*e+F(8,900)<y-y**3/6
print('finite strip angle < 11/50')
