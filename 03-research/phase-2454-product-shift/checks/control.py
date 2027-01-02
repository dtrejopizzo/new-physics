from fractions import Fraction as F
def mul(a,b):
 x,y=a
 u,v=b
 return x*u-y*v,x*v+y*u
def norm(a):
 return sum(x*x for x in a)
n=0
for i in range(-32,33):
 t=F(i,8)
 z=((1-t*t)/(1+t*t),2*t/(1+t*t))
 u=t*t/(1+t*t)
 a=(1-z[0],-z[1])
 zz=mul(z,z)
 b=(1-zz[0],-zz[1])
 assert norm(a)/8==u/2 and norm(b)<=16*u
 for x in range(-3,4):
  for y in range(-3,4):
   r=x*x+y*y
   if not r: continue
   v=norm((x*a[0]+y*b[0],x*a[1]+y*b[1]))/4
   ray=(x*x*norm(a)+y*y*norm(b)+2*x*y*sum(j*k for j,k in zip(a,b)))/(8*r)
   assert v==2*r*ray
   n+=1
print(n,'homogeneous checks and 65 dark-event controls')
