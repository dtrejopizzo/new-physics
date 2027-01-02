from fractions import Fraction as F
from itertools import combinations
r=F(1,128)
assert 2*(32*r+1024*r*r)**2<F(1,4)
assert (1+16*r)**2<2
for inv in (1,64,640,6400):
 m=1
 while 4**m<512**2*inv:m+=1
 assert 4**(m-1)<512**2*inv<=4**m
 print('1/a',inv,'m',m,'BT',8*(m+1))
# Exterior algebra control. Local projection of u_i is 4/5 times basis i.
# Outside component is 3/5 times basis i+4. Reference is column 2.
def add(state,i):
 out={}
 for occ,c in state.items():
  for j,b in ((i,F(4,5)),(i+4,F(3,5))):
   if j in occ:continue
   k=tuple(sorted(occ+(j,)))
   out[k]=out.get(k,0)+c*b*(-1)**sum(t<j for t in occ)
 return out
bath={(0,1,2):F(1)}
s=[add(add(bath,2),i) for i in (0,1)]
for i in range(2):
 for j in range(2):
  reduced={}
  for u,c in s[i].items():
   for v,b in s[j].items():
    if u[3:]==v[3:]:reduced[u[:3],v[:3]]=c*b
  assert reduced==({((0,1,2),(0,1,2)):F(3,5)**4} if i==j else {})
print('vacancy',F(3,5)**6,'success',F(3,5)**4,'all coherences erased')
