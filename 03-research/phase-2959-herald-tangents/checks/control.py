from fractions import Fraction as F
from itertools import product
# Full two-cell distribution at the central point. Coordinates x,y,b.
def add(a,b):
 return tuple(x+y for x,y in zip(a,b))
def gram(rows):
 return [[sum(p*u[i]*u[j] for p,u in rows) for j in range(3)] for i in range(3)]
def cell(target):
 yield F(1,2),(0,0,F(-1,2))
 for axis,sign in product(range(2),(-1,1)):
  u=((sign,0,sign) if target else (0,0,sign)) if not axis else (0,sign*int(target),0)
  yield F(1,8),add(u,(0,0,F(1,2)))
rows=[(p*q,add(u,v)) for (p,u),(q,v) in product(cell(True),cell(False))]
assert sum(p for p,u in rows)==1
assert all(sum(p*u[i] for p,u in rows)==0 for i in range(3))
G=gram(rows)
assert G==[[F(1,4),0,F(1,4)],[0,F(1,4),0],[F(1,4),0,1]]
for t,expected in [(F(1,4),(12,F(28,3))),(F(1,2),(6,5))]:
 costs=[]
 for flag in [0,F(1,2)]:
  info=t-t*t/(2*t+flag)
  costs.append(1/info+1/t)
 assert tuple(costs)==expected
 print('t',t,'fixed-frequency conditional cost',costs[0],'full cost',costs[1])
