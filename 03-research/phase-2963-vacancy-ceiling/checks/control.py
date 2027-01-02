from fractions import Fraction as F
from math import comb
from itertools import product
for v,t in product([F(1,64),F(1,10000),F(1,2)], [F(1,10),F(1,2),F(99,100),F(1)]):
 l=1-t
 d=F('.4975')+v/2
 L=v+(F('.99')-v)*l+F('.005')*l*l
 q=t*L
 weights={(1,1):v,(2,1):(F('.99')-v)/2,(2,2):F('.01')/4}
 mass=sum(w*comb(a,1)*t*l**(a-1)*l**(b-1) for (a,b),w in weights.items())
 assert sum(weights.values())==d and mass==q
 assert q+t*l*(2*d-F('1.985')-F('.005')*l)==v*t
 I=t*v*v/L
 assert I==(v*t)**2/q
 tagged=F('.98')**2*v*v*t*t/(4*(L+F('.005')*l*l))
 assert tagged<I
 assert (v+l)/3<=L<=v+l
 if v==F(1,64):
  print('t',t,'full directional info',I,'tagged info',tagged)
