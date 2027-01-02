from itertools import product
from fractions import Fraction as F
for d in range(1,6):
 n=d*d
 t=F(1,4*n)
 assert t*t*(2*n-1)<F(1,d*d)
 # Count all walks by whether they have used the marked loop.
 v=[1]+[0]*(n-1)
 w=[0]*n
 def step(a):
  return [(a[i-1] if i else a[0])+(a[i+1] if i+1<n else 0) for i in range(n)]
 for k in range(1,2*n):
  w2=step(w)
  w2[-1]+=v[-1]+w[-1]
  v,w=step(v),w2
  assert w[0]==int(k==2*n-1)
 print('memory',d,'first length',k,'marked returns',w[0])
n=4
for k in range(1,8):
 for signs in product((-1,1),repeat=k):
  def value(x):
   v=[F(1),0,0,0]
   for b in signs:
    r=step(v)
    r[-1]+=x*v[-1]
    v=[b*F(1,16)*(r[i]-(v[0] if not i else 0))+(v[0] if not i else 0) for i in range(n)]
   return v[0]
  assert abs(value(1)-value(-1))==2*F(1,16)**7*int(k==7)
print('binary signed paths through length 7 checked')
tv=F(1,16)**7
assert (100000//7)*tv<F(54,10**6)
print('seven-shot block product TV below 54 ppm at 100000 shots')
# Three adjacent steps needed on each side, then count longer runs by row sums.
t=F(1,16)
tail=t**3+(2*t)**4/(1-2*t)
assert 100000*t*tail**2 < F('.00172')
print('unreset adaptive TV below 0.00172 at 100000 shots')
