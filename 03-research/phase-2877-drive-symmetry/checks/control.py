from fractions import Fraction as F
assert 16**2*F(1,5)*F(4,5)==F('6.4')**2
n=0
for i in range(51):
 for j in range(51):
  p,q=F(i,50),F(j,50)
  if not p+q: continue
  l=(p-q)/(p+q)
  assert p*(l-l*l/2)+q*(-l-l*l/2)==(p-q)**2/(2*(p+q))
  assert all(-F(3,2)<=a-l*l/2<=F(1,2) for a in (l,-l))
  n+=1
print('cell checks',n)
