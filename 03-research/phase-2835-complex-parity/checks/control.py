from fractions import Fraction as F
k=F('1.00381')
g=F('.03441')
assert (g-6*k*F('.000000949'))**2>g*k*F('.033732052')/(1-4*(k-1))
best=0
for i in range(80):
 for j in range(80):
  a,b=F(i,100),F(j,100)
  x,y=a+F(1,100),b+F(1,100)
  q=max(u+v-2*u*v for u in (a,x) for v in (b,y))
  r=max(q/4,(x*(1-a)+y*(1-b))/4)
  assert r*g<(1-x)*(1-y)
  def term(m,n,z):
   return min(1,g*(m/(1-m)+n/(1-n))/(1-r*g/z)) if z>r*g else 1
  best=max(best,r*(term(x,y,(1-x)*(1-y))+term(1-a,1-b,a*b)))
cap=g*(1+best)+F('.000189')
print('relative correction millionths upper',int(best*10**6)+1)
print('finite ceiling millionths upper',int(cap*10**6)+1)
print('achieved percent lower',int(F('.0319524')*100/cap))
