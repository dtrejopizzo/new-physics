from fractions import Fraction as F
def mul(a,b):
 x,y=a
 u,v=b
 return x*u-y*v,x*v+y*u
def norm(a):
 return sum(x*x for x in a)
n=0
for i in range(-20,21):
 t=F(i,5)
 z=((1-t*t)/(1+t*t),2*t/(1+t*t))
 for c in [(1,0),(0,1),(1,1)]:
  w=mul((z[0]-1,z[1]),c)
  for f in [(1,0),(0,0),(F(1,10),F(1,20))]:
   h=(f[0]+z[0]-1,f[1]+z[1])
   d=mul(w,mul((f[0],-f[1]),h))[0]
   assert d*d<=2*w[0]**2*norm(f)**2+2*norm(w)*norm(f)*norm((z[0]-1,z[1]))
   n+=1
for k in range(1,51):
 r=F(1,4*k*k)
 assert k**3*8*r*r==F(1,2*k)
 assert k**3*2*r==F(k,2)
print(n,'interference controls and 50 budget pairs')
