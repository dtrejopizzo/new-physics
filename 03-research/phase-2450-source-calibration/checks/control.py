from fractions import Fraction as F
def mul(z,w):
 a,b=z
 c,d=w
 return a*c-b*d,a*d+b*c
for i in range(-50,51):
 t=F(i,10)
 z=((1-t*t)/(1+t*t),2*t/(1+t*t))
 assert sum(x*x for x in z)==1
 v=mul((1+z[0],z[1]),z)
 assert tuple(x-y for x,y in zip(v,z))==mul(z,z)
for i in range(1,50):
 s=F(i,100)
 assert (2+2*s)/(4*s+2)<1 and F(1,2)+s>=2*s
assert F(1,8)+2*F(1,8)==F(3,8)
print('101 phases, 49 powers and diffuse occupation verified')
