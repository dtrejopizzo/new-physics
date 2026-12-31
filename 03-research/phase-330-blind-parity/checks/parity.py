from fractions import Fraction as F
from math import factorial
from itertools import product
# Worst-case joint parity table and deterministic local strategies
bits=(0,1)
signs=(-1,1)
def delta(w):return (w[0]-w[1]-w[2]+w[3])/4
def score(a,b,w):
 return F(sum((-1)**(x*y)*s*t*w[2*a[2*x+i]+b[2*y+j]]
              for x,y in product(bits,repeat=2)
              for i,s in enumerate(signs) for j,t in enumerate(signs)),16)
tables=list(product(bits,repeat=4))
mx=F(0)
for w in product(signs,repeat=4):
 for a,b in product(tables,repeat=2):
  v=score(a,b,w)
  pred=F(w[0]-w[1]-w[2]+w[3],16)*sum((-1)**(x*y)*(a[2*x+1]-a[2*x])*(b[2*y+1]-b[2*y]) for x,y in product(bits,repeat=2))
  assert v==pred
  mx=max(mx,abs(v))
print('local extremum',mx)
n=40000
p=F(325,10000)
gamma=F(92,100)
e=F(99,100)
target=F(53,100)
mu=F(88,100)*gamma*e**2*F(7071,10000)
assert 2*7071**2<10000**2 and mu>target
def tail(gap):
 x=n*gap**2/2
 return 1/sum(x**i/factorial(i) for i in range(80))
failure=tail(mu-target)+2*(1+p)**n/2**(n*6//100)
false=tail(target-mx)
print('power mean floor ppm',int(mu*10**6))
print('false positive and miss ceilings per billion',1+int(false*10**9),1+int(failure*10**9))
