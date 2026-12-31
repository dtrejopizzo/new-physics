from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(55))
m=F(1,10)
u=F(19,200)
t=u+(1-u)/4
b=F(9,10)
v=b*m
r=m
L=F(19,20)
X=L*(1-t)*F(4,5)
Y=L*F(19,20)*b*(1-m)**2/((1-u)*(1-v)*4*t)
factor=1/(1/(1-r)+m*(1-b)/(r*(1-v)))
assert X+Y*factor>F(102,100)
print('X',X,'Y floor',Y*factor,'total',X+Y*factor)
e=F(47,1000)
p1=F(1,5)
p0=(m-u*p1)/(1-u)
def mark(p): return (1-r)*p/(r+(1-r)*p)
assert mark(p1)-mark(p0)>4*e
fail=2*tail(9)
for prob,p,k in [(u,p1,1600),((1-u)/4,p0,2600)]:
    mu=95000*prob*F(4,5)*(r+(1-r)*p)
    assert mu>k
    fail+=tail((mu-k)**2/(2*mu))+2*tail(2*k*e**2)
assert fail<F(1,200)
print('mark gap',mark(p1)-mark(p0),'threshold',2*e,'failure < 1/200')
