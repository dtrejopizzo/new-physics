from fractions import Fraction as F
from math import factorial
b,w=830,7
v=F(77952581,320000000)
d=F(1,25)
D=2*d
J=b-w+1
def cov(h):
    a=(4/v**2-1)*(w-h)/w**2
    r=(2*a+a*a)/30
    return 2*r+r*r
risk=(cov(0)+2*sum(cov(h) for h in range(1,w)))/J+4*b*D**2/J**2+(D**2*(4*w*w-1)/6+8*d*d/w)**2
assert risk<F('.14')
mu=(v/2)**2*sum((9-l)*(1-D**2*(2*l+1)**2/2) for l in range(1,9))
assert mu>F('.406')
n=(b//9)*120
assert n==11040
for t,V,M in [(F('.20'),18,36),(F('.206'),18+9*(4*v)**2/2,F(9,2)+36*(v/2)**2)]:
    x=n*t*t/(2*(V+M*t/3))
    assert sum(x**i/factorial(i) for i in range(35))>20000
    print("exponent lower thousandths",int(x*1000))
print("risk upper millionths",int(risk*10**6)+1)
