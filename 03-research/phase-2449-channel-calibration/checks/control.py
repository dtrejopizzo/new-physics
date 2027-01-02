from fractions import Fraction as F
n=0
for j in range(1,50):
 s=F(j,100)
 t=(2+2*s)/(4*s+2)
 assert t<1 and F(1,2)+s>=2*s
assert (1+F(1,8))/(1+F(1,4))==F(9,10)
for m in (1,2,4,8,16,32):
 floor=F(1,m)
 delta=F(1,100*m*m)
 for i in range(1,17):
  w=F(i,8)
  for l in range(9):
   p=w+m*F(l,8)
   k=w/2
   assert max(floor,k*k/(p+floor))>=F(4,5)*max(floor,k*k/p)
   for sign in (-1,1):
    r=p+floor+sign*4*m*delta
    assert r>0
    assert max(floor,k*k/(p+floor))<=4*max(floor,(k-sign*delta)**2/r)
    n+=1
print(n,'perturbation checks and 49 smoothness exponents')
