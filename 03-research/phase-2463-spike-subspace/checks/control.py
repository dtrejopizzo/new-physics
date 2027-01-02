from fractions import Fraction as F
for i in range(1,50):
 s=F(i,100)
 p=max(4*s+F(3,2),2*s+2)
 assert 2-p<=-2*s and F(3,2)-p<=-4*s
 assert (1-p)/2<=-2*s
for l in range(2,102):
 D=l*l
 q=F(l,D)
 for e in [F(1,D),F(1,l),F(1,2)]:
  d=e+F(1,l)
  assert (e*e+q/l**2)/d<=2*e
  assert 1/(D*D*q*d)<=e
  for j in range(4,21):
   v=j*d
   assert (v+e)/(v-1/F(l))**2<=3/v
print('49 powers, 300 residual budgets, 5100 high weights')
