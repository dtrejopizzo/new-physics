from fractions import Fraction as F
n=0
for a in map(F,['.08','.385','.62']):
 for x,z in [(F('.17'),F('.015')/35),(F('.03'),F('.07'))]:
  s=x+z
  for c,t in [(F(3,5),F(4,5)),(0,1),(-1,0)]:
   for u in [-1,0,1]:
    for v in [-1,0,1]:
     for g in [-1,0,1]:
      h=u+c*v;j=u-c*v;y=F('.001')
      p=(a+x)*h+z*j+t*v*y+a*z*(g-2*u)
      q=(1-s)*a*h+a*(2*x*h+z*g)+(1-a)*(x*h+z*j)+t*v*y
      assert p==q
      f=(a+x-a*z)*(h*h+t*t*v*v)+(z-a*z)*(j*j+t*t*v*v)+2*t*u*v*y+a*z*g*g
      e=(1-s)*(a*h)**2+a*(4*x*h*h+z*g*g)+(1-a)*(x*h*h+z*j*j+s*(t*v/(1-a))**2)+2*t*u*v*y
      assert f-e==a*((1-a+a*s-3*x-z)*h*h+(1-2*z-s/(1-a))*t*t*v*v)
      n+=1
a=F('.62');x=F('.17');z=F('.015')/35
assert 1-a+a*(x+z)-3*x-z<0
assert F('.075357')+4*F('.000272')<F('.077')
assert F('.615')>F('.2')*F('2.615')
print('signed moment pairs',n)
