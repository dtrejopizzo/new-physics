from fractions import Fraction as Q
n=0
for i in range(17):
 e=Q(i,32)
 for j in range(9):
  t=Q(j,20)
  a,b=(1-t*t)/(1+t*t),2*t/(1+t*t)
  for k in range(17):
   x=e+(1-2*e)*Q(k,16)
   A=x*a*a+(1-x)*b*b
   c=abs(2*x-1)*a*b
   assert c<=(1-2*e)*a*b and A*(1-A)-c*c==x*(1-x)>=e*(1-e)
   for u in [Q(1,1000),Q(1,4),Q(1)]:
    z=c*u
    y=16*x*(1-x)*u*u
    if z:
     assert z*z/(z+y)>=min(z,z*z/y if y else z)/2
    n+=1
for i in range(73):
 g=Q(i,72)
 r=max(Q(1,16),min(Q(5,72),Q(1,24)+g/8))
 assert (r>Q(1,16))==(g>Q(1,6))
 assert (r==Q(5,72))==(g>=Q(2,9))
 assert 6*r==Q(1,2)+max(-2*r,-Q(1,6),min(-Q(1,12),g-2*r-Q(1,6)))
print(n,'bit checks and 73 exponent balances')
