from fractions import Fraction as F
from itertools import combinations
# Eight orbitals, four exterior vacancies, four occupied local orbitals.
# Each creation has amplitudes 3/5 exterior and 4/5 local.
def add(state,i):
 out={}
 for occ,c in state.items():
  for j,w in [(i,F(4,5)),(4+i,F(3,5))]:
   if j in occ:continue
   idx=tuple(sorted(occ+(j,)))
   out[idx]=out.get(idx,0)+(-1)**sum(k<j for k in occ)*c*w
 return out
bath={(0,1,2,3):F(1)}
for k in (1,2,3,4):
 states=[]
 for subset in combinations(range(4),k):
  x=bath
  for j in subset:x=add(x,j)
  states.append(x)
 for i,x in enumerate(states):
  for j,y in enumerate(states):
   s=sum(c*d for u,c in x.items() for v,d in y.items() if u[4:]==v[4:])
   assert s==(F(9,25)**k if i==j else 0)
 print('degree',k,'Gram entries',len(states)**2,'common weight',F(9,25)**k)
