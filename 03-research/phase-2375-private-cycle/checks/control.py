from fractions import Fraction as F
from math import factorial
a=F(1,4)
X=a**4/12-a**5/20
Y=a**5/20-a**6/30-X/2
C=900*(28*Y**2-X**2)/a**5
assert C==F('0.175537109375') and C-F('.024')>F('.15')
N=100000
t=F('.04')
x=N*(F('.9')*t)**2/(2*(4+8*F('.9')*t/3))
assert 8/sum(x**i/factorial(i) for i in range(40))<F(1,N)
r=F('.01265')
assert r*r>F(16,N)
risk=(r+F('.008'))**2/F('.10')**2+F(1,N)
assert risk<F('.043')
print("contrast",C,"exponent",x,"risk upper",risk)
