from fractions import Fraction as F
from math import factorial
# squared Rabi frequencies in units of pi squared
assert F(1,4)+F(3,4)==1
# trace-one second moments of uniform signed body diagonals
from itertools import product
axes=list(product((-1,1),repeat=3))
for i in range(3):
    for j in range(3):
        assert F(sum(r[i]*r[j] for r in axes),24)==F(int(i==j),3)
q=F(17,20)
v=F(4,5)
c=F(577,1000)
assert 3*c*c<1
gap=q*(v*F(7,8)*c*(1-(F(22,7)/16)**2/2)-F(5,24))-F(1,8)
assert gap>F(1,30)
assert F(1,8)-F(7,96)>F(1,20)
def tail(n,d):
    x=n*d*d/8
    return 1/sum(x**j/factorial(j) for j in range(81))
n=50000
for name,t in [('false_alarm',16*tail(n,F(1,20))),('miss',tail(n,F(1,30)))]:
    print(name,'upper ppb',int(t*10**9)+1)
    assert t<F(1,1000)
risk,B=min((F(4,j*j)+48*j/(n*q*v*v),j) for j in range(1,101))
assert 2*n==100000
print('bins',B,'squared chord risk upper ppm',int(risk*10**6)+1)
print('shared local information',q*v*v/3)
