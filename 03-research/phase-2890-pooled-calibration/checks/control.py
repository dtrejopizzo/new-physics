from fractions import Fraction as F
U,V,a,t,u,v,h=map(F,['.005','.19','.79','.195','.055','.14','.98'])
assert u+v==t
assert F('.1756')**2<U*V/(4*u*v)<F('.1757')**2
for g in [F('.1756'),F('.1757')]:
 for x,z,i,j in [(0,a*V,0,0),(1-a-U,(1-a)*(1-V),0,0),(F('.3975'),F('.3399'),1,0),(F('.3975'),F('.3399'),0,1)]:
  n=x-g*((1/h-u)*i+u*j)
  c=n+(z-x-g*(v-u)*(j-i))/(h*t)
  assert n>=0 and c>F('.004')
M,N=20000,80000
e=F('.01')
tail=(1+e)**M/2**400
assert tail<F(1,10**32)
bias=e**(M+1)+(M+1)*tail
assert bias<F(1,10**27)
var=(M*e+e**2)/(h*(M+1))**2
I=t/(F('.99')*(1-t))
assert I<F('.245') and F('1.415')**2>2
assert N*I<141**2
leak=N*3*F(1,10**9)
joint=141*bias/2+F('1.415')*N*I*var/4+leak
assert joint<F('.0039')
assert var<F('.000722')**2
conditional=141*F('.000722')/2+leak
assert conditional<F('.052')
print('decoder and tail OK')
print('joint TV ceiling ppm',int(joint*10**6)+1)
print('mean conditional TV ceiling ppm',int(conditional*10**6)+1)
