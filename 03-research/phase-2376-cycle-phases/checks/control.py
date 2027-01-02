from fractions import Fraction as F
from math import factorial
a=F('.35')
X=a**4/12-a**5/20
Y=a**5/20-a**6/30-X/2
C=900*(28*Y**2-X**2)/a**5
assert C==F('.243601815625') and C-F('.016')>F('.225')
for k in [(1,0,0,1),(0,0,0,1)]:
    assert sum(x*y for x,y in zip(k,(1,-1,-1,1)))==1+k[0]
N=100000
x=F('.9')*F('.058')
v=N*x*x/(2*(8+16*x/3))
bad=F('.000004')
assert 32/sum(v**j/factorial(j) for j in range(45))<bad
r=F('.01265')
assert r*r>F(16,N)
risk=((2*r+F('.008')+4*F('.06')*(r+F('.002'))/(2*F('.165')))/F('.225'))**2+4*bad
assert risk<F('.039')
print("contrast",C,"exponent",v,"risk upper",risk)
