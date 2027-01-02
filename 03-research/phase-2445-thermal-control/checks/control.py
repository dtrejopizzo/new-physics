from fractions import Fraction as F
grid=[F(i,16) for i in range(17)]
n=0
for x in grid:
 for h in grid:
  for z in grid:
   t=(1-h)*(z*x+(1-z)*(1-x))
   a,d=t+h*x,t+h*(1-x)
   v=x*(1-x)
   assert h*v<=a*d and (a+d)*v<=2*a*d
   if x==F(1,2):
    assert a==d==x
   n+=1
print(n,'thermal filters verified at unit residual coherence')
