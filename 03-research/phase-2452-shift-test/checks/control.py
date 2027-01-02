from fractions import Fraction as F
def mul(a,b):
 x,y=a
 u,v=b
 return x*u-y*v,x*v+y*u
def sub(a,b):
 return tuple(x-y for x,y in zip(a,b))
one=(1,0)
for i in range(-50,51):
 t=F(i,10)
 z=((1-t*t)/(1+t*t),2*t/(1+t*t))
 w=sub(z,one)
 assert sub(sub(mul(z,z),z),w)==mul(w,w)
 assert (mul(w,w)==(0,0))==(i==0)
for i in range(17):
 for j in range(17):
  e,p=F(i,16),F(j,16)
  both=p*e*e
  ignored=both+p*e*(1-e)
  assert ignored==p*e and both==e*ignored
print('101 shift identities and 289 thinning checks')
