from fractions import Fraction as F
n=0
for a in map(F,['.6','.62','.65']):
 p=a+F('.05');q=1-p
 for x,z in [(F('.17'),F('.015')/35),(F('.03'),F('.07'))]:
  s=x+z
  for c,t in [(F(3,5),F(4,5)),(0,1),(-1,0)]:
   for u in [-1,0,1]:
    for v in [-1,0,1]:
     for g in [-1,0,1]:
      h=u+c*v;j=u-c*v;y=F('.001')
      k=(a*g+(p-a)*j-q*a*h)/p
      assert (a+x)*h+z*j+t*v*y+a*z*(g-2*u)==(1-s)*a*h+p*(x*(1+a)*h+z*k)+q*(x*(1+a)*h+z*(j+a*h))+t*v*y
      f=(a+x-a*z)*(h*h+t*t*v*v)+(z-a*z)*(j*j+t*t*v*v)+2*t*u*v*y+a*z*g*g
      e=(1-s)*(a*h)**2+x*((1+a)*h)**2+z*(p*k*k+q*(j+a*h)**2)+s*(t*v)**2/q+2*t*(u+a*h)*v*y
      H=1-a-2*x-(1-a)*(1+q*a/(p-a))*z
      D=1-2*z-s*p/(a*q)
      assert f-e==a*(H*h*h+D*(t*v)**2-2*h*t*v*y+z*(p-a)/p*(g-j+q*a*h/(p-a))**2)
      n+=1
assert F('.2')>F('.15')*(1+F('.73')/F('.75')-F('.65'))
assert F('.13')*(2+F('.75')/(F('.73')*F('.25')))<1
assert F('.4')*(1+F('.35')*F('.65')/F('.05'))<=F('2.22')
assert 1-F('.1')-F('.2')*F('.70')/F('.195')>F('.18')
assert F('.18')*F('.189')>4*F('.15')*F('.05')
print('offset moment pairs',n,'uniform margins OK')
